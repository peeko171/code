# dfs_to_dsk.py
#
# Paste the Acorn BBC DFS hexadecimal dump below, and place a bootable
# Apple DOS 3.3 disk image named dos.dsk in the same directory.

import os
import struct
from typing import Dict, Iterable, List, Tuple


DFS_HEX = r"""
555345522044495348454C4C4F2020244849202020202024000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000004B00000004100320001923801000CC03001923800D00CC02000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000D000A0B20F120224849220DFF0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000D000A0E20F1202248454C4C4F220DFF000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
"""

REQUESTED_CHANGES = "KEEP ALL PROGRAMS AS-IS"

BASE_DISK = "dos.dsk"
OUTPUT_DISK = "disk.dsk"

DISK_SIZE = 143_360
SECTOR_SIZE = 256
CATALOG_TRACK = 17
FILE_START_TRACK = 18
VTOC_SECTOR_OFFSETS = range(0x38, 0xC4, 4)
CATALOG_ENTRY_OFFSETS = (
    0x0B,
    0x2E,
    0x51,
    0x74,
    0x97,
    0xBA,
    0xDD,
)

BBC_TOKENS = {
    0xF1: "PRINT ",
    0xE5: "GOTO ",
    0xE3: "FOR ",
    0xED: "NEXT ",
    0xE7: "IF ",
    0x8C: "THEN ",
    0xE8: "INPUT ",
    0xF4: "REM ",
}

APPLESOFT_TOKENS = {
    "PRINT": 0xBA,
    "GOTO": 0xAB,
    "FOR": 0x81,
    "NEXT": 0x82,
    "IF": 0xAD,
    "THEN": 0xC4,
    "INPUT": 0x84,
    "REM": 0xB2,
    "END": 0x80,
    "LIST": 0x9B,
    "RUN": 0xCC,
    "DIM": 0x86,
    "LET": 0xB7,
}


def decode_hex_dump(text: str) -> bytes:
    text = text.strip().lower()

    text = text.replace("0x", "")
    text = text.replace("0:", "")
    text = text.replace(":", "")
    text = text.replace(",", "")
    text = text.replace("-", "")
    text = "".join(character for character in text if character in "0123456789abcdef")

    if len(text) % 2:
        raise ValueError("The hexadecimal dump has an odd number of digits")

    return bytes.fromhex(text)


def dos_sector_offset(track: int, sector: int) -> int:
    if not 0 <= track < 35:
        raise ValueError("Invalid DOS track {}".format(track))
    if not 0 <= sector < 16:
        raise ValueError("Invalid DOS sector {}".format(sector))

    return (track * 16 + sector) * SECTOR_SIZE


def next_sector(track: int, sector: int) -> Tuple[int, int]:
    sector += 1
    if sector == 16:
        sector = 0
        track += 1
    return track, sector


def parse_dfs(dfs: bytes) -> List[Dict]:
    if len(dfs) < 512:
        raise ValueError("The DFS image is shorter than its 512-byte catalog")

    file_count = min(dfs[0x0105] // 8, 31)
    files = []

    for index in range(1, file_count + 1):
        name_offset = index * 8
        metadata_offset = 0x0100 + name_offset

        name_bytes = dfs[name_offset:name_offset + 7]
        name = name_bytes.rstrip(b" \x00").decode("ascii", "replace")

        directory_byte = dfs[name_offset + 7]
        directory = chr(directory_byte & 0x7F)
        locked = bool(directory_byte & 0x80)

        load_address = struct.unpack_from("<H", dfs, metadata_offset)[0]
        exec_address = struct.unpack_from("<H", dfs, metadata_offset + 2)[0]

        length = struct.unpack_from("<H", dfs, metadata_offset + 4)[0]
        length |= ((dfs[metadata_offset + 6] >> 4) & 0x03) << 16

        start_sector = dfs[metadata_offset + 7]
        start_sector |= (dfs[metadata_offset + 6] & 0x03) << 8

        source_offset = start_sector * 256
        end_offset = source_offset + length

        if end_offset > len(dfs):
            raise ValueError(
                "File {!r} runs beyond the supplied DFS image".format(name)
            )

        files.append({
            "name": name,
            "directory": directory,
            "locked": locked,
            "load_address": load_address,
            "exec_address": exec_address,
            "length": length,
            "start_sector": start_sector,
            "payload": dfs[source_offset:end_offset],
        })

    return files


def is_bbc_basic(payload: bytes) -> bool:
    return len(payload) >= 4 and payload[0] == 0x0D


def decode_bbc_basic(payload: bytes) -> List[Tuple[int, str]]:
    lines = []
    offset = 0

    while offset < len(payload):
        if payload[offset] == 0xFF:
            break

        if payload[offset] != 0x0D:
            raise ValueError(
                "Invalid BBC BASIC line marker at 0x{:04X}".format(offset)
            )

        if offset + 4 > len(payload):
            break

        line_number = (
            payload[offset + 1] << 8
        ) | payload[offset + 2]

        line_length = payload[offset + 3]
        if line_length < 4:
            raise ValueError(
                "Invalid BBC BASIC line length at 0x{:04X}".format(offset)
            )

        body_end = offset + line_length
        if body_end > len(payload):
            body_end = len(payload)

        body = payload[offset + 4:body_end].rstrip(b"\x0D")
        text_parts = []

        for byte in body:
            if byte in BBC_TOKENS:
                text_parts.append(BBC_TOKENS[byte])
            elif 0x20 <= byte < 0x7F:
                text_parts.append(chr(byte))
            else:
                text_parts.append("<${:02X}>".format(byte))

        lines.append((
            line_number,
            "".join(text_parts).rstrip(),
        ))

        offset += line_length

    return lines


def encode_applesoft_body(text: str) -> bytes:
    output = bytearray()
    upper = text.upper()
    index = 0

    while index < len(text):
        found = False

        for keyword, token in sorted(
            APPLESOFT_TOKENS.items(),
            key=lambda item: len(item[0]),
            reverse=True
        ):
            if upper.startswith(keyword, index):
                output.append(token)
                index += len(keyword)
                found = True
                break

        if found:
            continue

        character = text[index]
        if ord(character) < 128:
            output.append(ord(character) & 0x7F)
        else:
            output.append(ord("?"))
        index += 1

    return bytes(output)


def encode_applesoft_program(lines: Iterable[Tuple[int, str]]) -> bytes:
    lines = list(lines)
    if not lines:
        raise ValueError("Cannot encode an empty Applesoft program")

    address = 0x0801
    program = bytearray()

    for line_number, text in lines:
        body = encode_applesoft_body(text)
        next_address = address + 4 + len(body) + 1

        program.extend(struct.pack("<H", next_address))
        program.extend(struct.pack("<H", line_number))
        program.extend(body)
        program.append(0)

        address = next_address

    program.extend(b"\x00\x00")
    return bytes(program)


def apply_requested_edits(files: List[Dict]) -> None:
    if REQUESTED_CHANGES.strip().upper() == "KEEP ALL PROGRAMS AS-IS":
        return

    raise NotImplementedError(
        "No concrete edit rules were supplied for {!r}".format(
            REQUESTED_CHANGES
        )
    )


def convert_file_payload(file: Dict) -> bytes:
    payload = file["payload"]

    if is_bbc_basic(payload):
        lines = decode_bbc_basic(payload)
        if not lines:
            raise ValueError(
                "BBC BASIC file {!r} contains no lines".format(
                    file["name"]
                )
            )
        return encode_applesoft_program(lines)

    text = payload.decode("latin-1", "replace")
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    lines = []
    line_number = 10

    for line in text.split("\n"):
        line = line[:200]
        lines.append((line_number, "REM " + line))
        line_number += 10

    if not lines:
        lines.append((10, "REM"))

    return encode_applesoft_program(lines)


def dos_filename(name: str) -> bytes:
    name = name.strip()

    if "." in name:
        name = name.split(".", 1)[1]

    name = name.upper()[:30]
    return name.encode("ascii", "replace")


def allocate_sectors(
    track: int,
    sector: int,
    count: int
) -> Tuple[List[Tuple[int, int]], int, int]:
    result = []

    for _ in range(count):
        if track >= 35:
            raise ValueError(
                "The disk ran out of file-data sectors"
            )

        result.append((track, sector))
        track, sector = next_sector(track, sector)

    return result, track, sector


def clear_converted_file_area(disk: bytearray) -> None:
    # Preserve DOS boot/system tracks 0-16.
    # Clear old DOS catalog sectors 15 through 1.
    for sector in range(1, 16):
        offset = dos_sector_offset(CATALOG_TRACK, sector)
        disk[offset:offset + SECTOR_SIZE] = b"\x00" * SECTOR_SIZE

    # Clear possible old file sectors on tracks 18-34.
    for track in range(FILE_START_TRACK, 35):
        for sector in range(16):
            offset = dos_sector_offset(track, sector)
            disk[offset:offset + SECTOR_SIZE] = b"\x00" * SECTOR_SIZE


def build_bootable_disk(files: List[Dict]) -> bytearray:
    if not os.path.exists(BASE_DISK):
        raise FileNotFoundError(
            "{} was not found; place your bootable DOS 3.3 "
            "dos.dsk image beside this script".format(BASE_DISK)
        )

    with open(BASE_DISK, "rb") as source:
        disk = bytearray(source.read())

    if len(disk) != DISK_SIZE:
        raise ValueError(
            "{} is {} bytes; it must be exactly 143360 bytes".format(
                BASE_DISK,
                len(disk),
            )
        )

    clear_converted_file_area(disk)

    for file in files:
        file["dos_program"] = convert_file_payload(file)

    allocated_by_track: Dict[int, set] = {}
    catalog_entries = []

    track = FILE_START_TRACK
    sector = 1

    for file in files:
        ts_track = track
        ts_sector = sector
        track, sector = next_sector(track, sector)

        allocated_by_track.setdefault(ts_track, set()).add(ts_sector)

        payload = (
            struct.pack("<H", len(file["dos_program"]))
            + file["dos_program"]
        )

        data_sector_count = max(
            1,
            (len(payload) + SECTOR_SIZE - 1) // SECTOR_SIZE,
        )

        data_addresses, track, sector = allocate_sectors(
            track,
            sector,
            data_sector_count,
        )

        for data_track, data_sector in data_addresses:
            allocated_by_track.setdefault(data_track, set()).add(
                data_sector
            )

        ts_list = bytearray(SECTOR_SIZE)
        ts_list[0] = 0
        ts_list[1] = 0
        ts_list[2] = 0
        ts_list[3] = 0
        ts_list[4] = 0
        ts_list[5] = 0
        ts_list[0x0C] = 0
        ts_list[0x0D] = 0

        for index, (data_track, data_sector) in enumerate(
            data_addresses
        ):
            offset = 0x0C + index * 2
            if offset + 1 >= SECTOR_SIZE:
                raise ValueError("Track/Sector list sector overflow")

            ts_list[offset] = data_track
            ts_list[offset + 1] = data_sector

        ts_list_offset = dos_sector_offset(ts_track, ts_sector)
        disk[
            ts_list_offset:
            ts_list_offset + SECTOR_SIZE
        ] = ts_list

        for index, (data_track, data_sector) in enumerate(
            data_addresses
        ):
            chunk = payload[
                index * SECTOR_SIZE:
                (index + 1) * SECTOR_SIZE
            ]

            data_offset = dos_sector_offset(
                data_track,
                data_sector,
            )

            disk[
                data_offset:
                data_offset + len(chunk)
            ] = chunk

            if len(chunk) < SECTOR_SIZE:
                disk[
                    data_offset + len(chunk):
                    data_offset + SECTOR_SIZE
                ] = b"\x00" * (SECTOR_SIZE - len(chunk))

        catalog_entries.append({
            "ts_track": ts_track,
            "ts_sector": ts_sector,
            "name": dos_filename(file["name"]),
            "sector_count": 1 + data_sector_count,
        })

    catalog_index = 0

    for catalog_sector in range(15, 0, -1):
        if catalog_index >= len(catalog_entries):
            break

        catalog = bytearray(SECTOR_SIZE)

        if catalog_sector == 15:
            catalog[0x01] = CATALOG_TRACK
            catalog[0x02] = 14
        elif catalog_sector > 1:
            catalog[0x01] = CATALOG_TRACK
            catalog[0x02] = catalog_sector - 1
        else:
            catalog[0x01] = 0
            catalog[0x02] = 0

        for entry_offset in CATALOG_ENTRY_OFFSETS:
            if catalog_index >= len(catalog_entries):
                break

            entry = catalog_entries[catalog_index]
            record = bytearray(b"\xA0" * 35)

            record[0x00] = entry["ts_track"]
            record[0x01] = entry["ts_sector"]
            record[0x02] = 0x02

            filename = entry["name"]
            for index in range(30):
                if index < len(filename):
                    record[0x03 + index] = filename[index] | 0x80
                else:
                    record[0x03 + index] = 0xA0

            record[0x21] = entry["sector_count"] & 0xFF
            record[0x22] = (
                entry["sector_count"] >> 8
            ) & 0xFF

            catalog[
                entry_offset:
                entry_offset + 35
            ] = record

            catalog_index += 1

        catalog_offset = dos_sector_offset(
            CATALOG_TRACK,
            catalog_sector,
        )

        disk[
            catalog_offset:
            catalog_offset + SECTOR_SIZE
        ] = catalog

    vtoc_offset = dos_sector_offset(CATALOG_TRACK, 0)
    vtoc = bytearray(disk[
        vtoc_offset:
        vtoc_offset + SECTOR_SIZE
    ])

    vtoc[0x01] = CATALOG_TRACK
    vtoc[0x02] = 15
    vtoc[0x03] = 3
    vtoc[0x06] = 0xFE
    vtoc[0x27] = 0x7A
    vtoc[0x34] = 0x23
    vtoc[0x35] = 0x10
    vtoc[0x36] = 0
    vtoc[0x37] = 1

    last_track = max(allocated_by_track, default=CATALOG_TRACK)
    vtoc[0x30] = last_track
    vtoc[0x31] = 1

    vtoc[0x38:0xC4] = b"\xFF\xFF\x00\x00" * 35

    for track_number in range(35):
        bitmap_offset = 0x38 + track_number * 4

        if track_number in (0, 1, 2, CATALOG_TRACK):
            vtoc[
                bitmap_offset:
                bitmap_offset + 4
            ] = b"\x00\x00\x00\x00"
        elif track_number in allocated_by_track:
            mask = 0xFFFF

            for sector_number in allocated_by_track[track_number]:
                mask &= ~(1 << (15 - sector_number)) & 0xFFFF

            vtoc[bitmap_offset] = (mask >> 8) & 0xFF
            vtoc[bitmap_offset + 1] = mask & 0xFF
            vtoc[bitmap_offset + 2] = 0
            vtoc[bitmap_offset + 3] = 0
        else:
            vtoc[
                bitmap_offset:
                bitmap_offset + 4
            ] = b"\xFF\xFF\x00\x00"

    disk[
        vtoc_offset:
        vtoc_offset + SECTOR_SIZE
    ] = vtoc

    return disk


def main() -> None:
    dfs = decode_hex_dump(DFS_HEX)
    if len(dfs) < 512:
        raise ValueError("No complete DFS catalog was supplied")

    files = parse_dfs(dfs)
    if not files:
        raise ValueError("The DFS catalog contains no files")

    apply_requested_edits(files)
    disk = build_bootable_disk(files)

    output = os.path.abspath(OUTPUT_DISK)
    with open(output, "wb") as output_file:
        output_file.write(disk)

    print(
        "Wrote {} bytes to {}".format(
            len(disk),
            output,
        )
    )
    print("Converted {} DFS file(s):".format(len(files)))

    for file in files:
        print(
            "  {:12} length={} load=${:04X} exec=${:04X}".format(
                file["name"],
                file["length"],
                file["load_address"],
                file["exec_address"],
            )
        )


if __name__ == "__main__":
    main()