# dsk-v3.py
#
# Paste the Acorn BBC DFS hexadecimal dump below, and place a bootable
# Apple DOS 3.3 disk image named dos.dsk in the same directory.

import os
import struct
from typing import Dict, Iterable, List, Set, Tuple

DFS_HEX = r"""
[PASTE YOUR MULTI-FILE HEX DUMP HERE]
"""

REQUESTED_CHANGES = "KEEP ALL PROGRAMS AS-IS"

BASE_DISK = "dos.dsk"
OUTPUT_DISK = "disk.dsk"

DISK_SIZE = 143_360
SECTOR_SIZE = 256
CATALOG_TRACK = 17
FILE_START_TRACK = 18
MAX_TS_ENTRIES_PER_SECTOR = 122  # (256 - 0x0C) // 2
MAX_APPLESOFT_LINE_NUMBER = 63999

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

# BBC BASIC II token map -> Applesoft-compatible keyword text
BBC_TOKENS = {
    0x80: "AND ",
    0x81: "DIV ",
    0x82: "EOR ",
    0x83: "MOD ",
    0x84: "OR ",
    0x85: "ERROR ",
    0x86: "LINE ",
    0x87: "OFF ",
    0x88: "STEP ",
    0x89: "SPC(",
    0x8A: "TAB(",
    0x8B: "ELSE ",
    0x8C: "THEN ",
    0x8E: "OPENIN ",
    0x8F: "PTR ",
    0x90: "PAGE ",
    0x91: "TIME ",
    0x92: "LOMEM ",
    0x93: "HIMEM ",
    0x94: "ABS(",
    0x95: "ACS(",
    0x96: "ADVAL(",
    0x97: "ASC(",
    0x98: "ASN(",
    0x99: "ATN(",
    0x9A: "BGET ",
    0x9B: "COS(",
    0x9C: "COUNT ",
    0x9D: "DEG(",
    0x9E: "ERL ",
    0x9F: "ERR ",
    0xA0: "EVAL(",
    0xA1: "EXP(",
    0xA2: "EXT ",
    0xA3: "FALSE ",
    0xA4: "FN ",
    0xA5: "GET ",
    0xA6: "INKEY(",
    0xA7: "INSTR(",
    0xA8: "INT(",
    0xA9: "LEN(",
    0xAA: "LN(",
    0xAB: "LOG(",
    0xAC: "NOT ",
    0xAD: "OPENUP ",
    0xAE: "OPENOUT ",
    0xAF: "PI ",
    0xB0: "POINT(",
    0xB1: "POS ",
    0xB2: "RAD(",
    0xB3: "RND(",
    0xB4: "SGN(",
    0xB5: "SIN(",
    0xB6: "SQR(",
    0xB7: "TAN(",
    0xB8: "TO ",
    0xB9: "TRUE ",
    0xBA: "USR(",
    0xBB: "VAL(",
    0xBC: "VPOS ",
    0xBD: "CHR$(",
    0xBE: "GET$(",
    0xBF: "INKEY$(",
    0xC0: "LEFT$(",
    0xC1: "MID$(",
    0xC2: "RIGHT$(",
    0xC3: "STR$(",
    0xC4: "STRING$(",
    0xC5: "EOF ",
    0xC6: "AUTO ",
    0xC7: "DELETE ",
    0xC8: "LOAD ",
    0xC9: "LIST ",
    0xCA: "NEW ",
    0xCB: "OLD ",
    0xCC: "RENUMBER ",
    0xCD: "SAVE ",
    0xCF: "PTR ",
    0xD0: "PAGE ",
    0xD1: "TIME ",
    0xD2: "LOMEM ",
    0xD3: "HIMEM ",
    0xD4: "SOUND ",
    0xD5: "BPUT ",
    0xD6: "CALL ",
    0xD7: "CHAIN ",
    0xD8: "CLEAR ",
    0xD9: "CLOSE ",
    0xDA: "CLG ",
    0xDB: "HOME ",       # BBC CLS -> Applesoft HOME
    0xDC: "DATA ",
    0xDD: "DEF ",
    0xDE: "DIM ",
    0xDF: "DRAW ",
    0xE0: "END ",
    0xE1: "ENDPROC ",
    0xE2: "ENVELOPE ",
    0xE3: "FOR ",
    0xE4: "GOSUB ",
    0xE5: "GOTO ",
    0xE6: "GCOL ",
    0xE7: "IF ",
    0xE8: "INPUT ",
    0xE9: "LET ",
    0xEA: "LOCAL ",
    0xEB: "MODE ",
    0xEC: "MOVE ",
    0xED: "NEXT ",
    0xEE: "ON ",
    0xEF: "VDU ",
    0xF0: "PLOT ",
    0xF1: "PRINT ",
    0xF2: "PROC ",
    0xF3: "READ ",
    0xF4: "REM ",
    0xF5: "REPEAT ",
    0xF6: "REPORT ",
    0xF7: "RESTORE ",
    0xF8: "RETURN ",
    0xF9: "RUN ",
    0xFA: "STOP ",
    0xFB: "COLOUR ",
    0xFC: "TRACE ",
    0xFD: "UNTIL ",
    0xFE: "WIDTH ",
    0xFF: "OSCLI ",
}

# Full Applesoft BASIC token table
APPLESOFT_TOKENS = {
    "END": 0x80,
    "FOR": 0x81,
    "NEXT": 0x82,
    "DATA": 0x83,
    "INPUT": 0x84,
    "DEL": 0x85,
    "DIM": 0x86,
    "READ": 0x87,
    "GR": 0x88,
    "TEXT": 0x89,
    "PR#": 0x8A,
    "IN#": 0x8B,
    "CALL": 0x8C,
    "PLOT": 0x8D,
    "HLIN": 0x8E,
    "VLIN": 0x8F,
    "HGR2": 0x90,
    "HGR": 0x91,
    "HCOLOR=": 0x92,
    "HPLOT": 0x93,
    "DRAW": 0x94,
    "XDRAW": 0x95,
    "HTAB": 0x96,
    "HOME": 0x97,
    "ROT=": 0x98,
    "SCALE=": 0x99,
    "SHLOAD": 0x9A,
    "TRACE": 0x9B,
    "NOTRACE": 0x9C,
    "NORMAL": 0x9D,
    "INVERSE": 0x9E,
    "FLASH": 0x9F,
    "COLOR=": 0xA0,
    "POP": 0xA1,
    "VTAB": 0xA2,
    "HIMEM:": 0xA3,
    "LOMEM:": 0xA4,
    "ONERR": 0xA5,
    "RESUME": 0xA6,
    "RECALL": 0xA7,
    "STORE": 0xA8,
    "SPEED=": 0xA9,
    "LET": 0xAA,
    "GOTO": 0xAB,
    "RUN": 0xAC,
    "IF": 0xAD,
    "RESTORE": 0xAE,
    "&": 0xAF,
    "GOSUB": 0xB0,
    "RETURN": 0xB1,
    "REM": 0xB2,
    "STOP": 0xB3,
    "ON": 0xB4,
    "WAIT": 0xB5,
    "LOAD": 0xB6,
    "SAVE": 0xB7,
    "DEF": 0xB8,
    "POKE": 0xB9,
    "PRINT": 0xBA,
    "CONT": 0xBB,
    "LIST": 0xBC,
    "CLEAR": 0xBD,
    "GET": 0xBE,
    "NEW": 0xBF,
    "TAB(": 0xC0,
    "TO": 0xC1,
    "FN": 0xC2,
    "SPC(": 0xC3,
    "THEN": 0xC4,
    "AT": 0xC5,
    "NOT": 0xC6,
    "STEP": 0xC7,
    "+": 0xC8,
    "-": 0xC9,
    "*": 0xCA,
    "/": 0xCB,
    "^": 0xCC,
    "AND": 0xCD,
    "OR": 0xCE,
    ">": 0xCF,
    "=": 0xD0,
    "<": 0xD1,
    "SGN": 0xD2,
    "INT": 0xD3,
    "ABS": 0xD4,
    "USR": 0xD5,
    "FRE": 0xD6,
    "SCRN(": 0xD7,
    "PDL": 0xD8,
    "POS": 0xD9,
    "SQR": 0xDA,
    "RND": 0xDB,
    "LOG": 0xDC,
    "EXP": 0xDD,
    "COS": 0xDE,
    "SIN": 0xDF,
    "TAN": 0xE0,
    "ATN": 0xE1,
    "PEEK": 0xE2,
    "LEN": 0xE3,
    "STR$": 0xE4,
    "VAL": 0xE5,
    "ASC": 0xE6,
    "CHR$": 0xE7,
    "LEFT$": 0xE8,
    "RIGHT$": 0xE9,
    "MID$": 0xEA,
}

SORTED_APPLESOFT_TOKENS = sorted(
    APPLESOFT_TOKENS.items(),
    key=lambda item: len(item[0]),
    reverse=True,
)


def decode_hex_dump(text: str) -> bytes:
    cleaned_lines = []
    for line in text.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        # Strip optional address prefix like "00000000:" or "0000:"
        if ":" in line:
            prefix, rest = line.split(":", 1)
            if all(c in "0123456789abcdefABCDEFxX" for c in prefix.strip()):
                line = rest
        # Strip optional trailing ASCII preview column (e.g. "|....|")
        if "|" in line:
            line = line.split("|", 1)[0]
        cleaned_lines.append(line)

    joined = "".join(cleaned_lines).lower()
    joined = joined.replace("0x", "").replace(",", "").replace("-", "")
    hex_chars = "".join(c for c in joined if c in "0123456789abcdef")

    if len(hex_chars) % 2:
        raise ValueError("The hexadecimal dump has an odd number of digits")
    return bytes.fromhex(hex_chars)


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


def decode_bbc_line_number(b1: int, b2: int, b3: int) -> int:
    """Decode BBC BASIC's 3-byte encoded target line number (following 0x8D)."""
    low = ((b1 << 2) & 0xC0) ^ b2
    high = ((b1 << 4) & 0xC0) ^ b3
    return (high << 8) | low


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

        line_number = (payload[offset + 1] << 8) | payload[offset + 2]
        if line_number > MAX_APPLESOFT_LINE_NUMBER:
            raise ValueError(
                "BBC BASIC line number {} exceeds Applesoft maximum ({})".format(
                    line_number, MAX_APPLESOFT_LINE_NUMBER
                )
            )

        line_length = payload[offset + 3]
        if line_length < 4:
            raise ValueError(
                "Invalid BBC BASIC line length at 0x{:04X}".format(offset)
            )

        body_end = min(offset + line_length, len(payload))
        body = payload[offset + 4:body_end].rstrip(b"\x0D")

        text_parts = []
        i = 0
        in_quotes = False
        in_rem = False

        while i < len(body):
            byte = body[i]

            if in_rem:
                if 0x20 <= byte < 0x7F:
                    text_parts.append(chr(byte))
                else:
                    text_parts.append("?")
                i += 1
                continue

            if byte == ord('"'):
                in_quotes = not in_quotes
                text_parts.append('"')
                i += 1
                continue

            if in_quotes:
                if 0x20 <= byte < 0x7F:
                    text_parts.append(chr(byte))
                else:
                    text_parts.append("?")
                i += 1
                continue

            if byte == 0x8D and i + 3 < len(body):
                target_line = decode_bbc_line_number(
                    body[i + 1], body[i + 2], body[i + 3]
                )
                text_parts.append(str(target_line))
                i += 4
            elif byte in BBC_TOKENS:
                text_parts.append(BBC_TOKENS[byte])
                if byte == 0xF4:  # REM
                    in_rem = True
                i += 1
            elif 0x20 <= byte < 0x7F:
                text_parts.append(chr(byte))
                i += 1
            else:
                text_parts.append("<${:02X}>".format(byte))
                i += 1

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
    in_quotes = False
    in_rem = False

    while index < len(text):
        character = text[index]

        # Preserve characters verbatim inside REM comments or string literals
        # Strip null bytes (0x00) so Applesoft doesn't prematurely end the line
        if in_rem or in_quotes:
            if character == '"' and not in_rem:
                in_quotes = False
            code = ord(character)
            if code == 0:
                output.append(ord(" "))
            elif code < 128:
                output.append(code & 0x7F)
            else:
                output.append(ord("?"))
            index += 1
            continue

        # Enter string literal mode on opening quote
        if character == '"':
            in_quotes = True
            output.append(ord('"'))
            index += 1
            continue

        # Check for Applesoft keywords outside strings and comments
        found = False
        for keyword, token in SORTED_APPLESOFT_TOKENS:
            if upper.startswith(keyword, index):
                output.append(token)
                index += len(keyword)
                if keyword == "REM":
                    in_rem = True
                found = True
                break

        if found:
            continue

        # Normalize lowercase characters outside quotes/REM to uppercase for Applesoft
        up_char = character.upper()
        code = ord(up_char)
        if code == 0:
            output.append(ord(" "))
        elif code < 128:
            output.append(code & 0x7F)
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
        if not 0 <= line_number <= MAX_APPLESOFT_LINE_NUMBER:
            raise ValueError(
                "Line number {} out of Applesoft range (0..{})".format(
                    line_number, MAX_APPLESOFT_LINE_NUMBER
                )
            )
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

    # Non-BASIC fallback: wrap printable text lines in safe REM statements
    sanitized = bytes(
        b if (0x20 <= b < 0x7F or b in (0x0A, 0x0D)) else ord(".")
        for b in payload
    )
    text = sanitized.decode("ascii", "replace")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = []
    line_number = 10
    for line in text.split("\n"):
        if line_number > MAX_APPLESOFT_LINE_NUMBER:
            break
        line = line[:200]
        lines.append((line_number, "REM " + line))
        line_number += 10
    if not lines:
        lines.append((10, "REM"))
    return encode_applesoft_program(lines)


def make_unique_dos_filename(
    name: str, directory: str, used_names: Set[str]
) -> bytes:
    clean = name.strip()
    if "." in clean:
        clean = clean.split(".", 1)[1]
    if directory and directory != "$":
        clean = "{}.{}".format(directory, clean)
    base = clean.upper()[:30] or "FILE"

    candidate = base
    counter = 1
    while candidate in used_names:
        suffix = "_{}".format(counter)
        candidate = base[: 30 - len(suffix)] + suffix
        counter += 1

    used_names.add(candidate)
    return candidate.encode("ascii", "replace")


def allocate_sectors(
    track: int, sector: int, count: int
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
    used_dos_names: Set[str] = set()
    catalog_entries = []
    track = FILE_START_TRACK
    sector = 1

    for file in files:
        payload = (
            struct.pack("<H", len(file["dos_program"]))
            + file["dos_program"]
        )
        data_sector_count = max(
            1,
            (len(payload) + SECTOR_SIZE - 1) // SECTOR_SIZE,
        )
        ts_sector_count = max(
            1,
            (data_sector_count + MAX_TS_ENTRIES_PER_SECTOR - 1)
            // MAX_TS_ENTRIES_PER_SECTOR,
        )

        # Allocate chained Track/Sector list sectors
        ts_addresses, track, sector = allocate_sectors(
            track,
            sector,
            ts_sector_count,
        )
        for ts_t, ts_s in ts_addresses:
            allocated_by_track.setdefault(ts_t, set()).add(ts_s)

        # Allocate data sectors
        data_addresses, track, sector = allocate_sectors(
            track,
            sector,
            data_sector_count,
        )
        for data_track, data_sector in data_addresses:
            allocated_by_track.setdefault(data_track, set()).add(
                data_sector
            )

        # Populate and write chained Track/Sector list sectors
        for ts_idx, (ts_t, ts_s) in enumerate(ts_addresses):
            ts_list = bytearray(SECTOR_SIZE)
            if ts_idx + 1 < len(ts_addresses):
                next_ts_t, next_ts_s = ts_addresses[ts_idx + 1]
                ts_list[0x01] = next_ts_t
                ts_list[0x02] = next_ts_s
            sector_offset_in_file = ts_idx * MAX_TS_ENTRIES_PER_SECTOR
            ts_list[0x05] = sector_offset_in_file & 0xFF
            ts_list[0x06] = (sector_offset_in_file >> 8) & 0xFF

            chunk_addrs = data_addresses[
                sector_offset_in_file : sector_offset_in_file + MAX_TS_ENTRIES_PER_SECTOR
            ]
            for entry_idx, (data_track, data_sector) in enumerate(chunk_addrs):
                offset = 0x0C + entry_idx * 2
                ts_list[offset] = data_track
                ts_list[offset + 1] = data_sector

            ts_list_offset = dos_sector_offset(ts_t, ts_s)
            disk[ts_list_offset:ts_list_offset + SECTOR_SIZE] = ts_list

        # Write file data sectors
        for index, (data_track, data_sector) in enumerate(
            data_addresses
        ):
            chunk = payload[
                index * SECTOR_SIZE:(index + 1) * SECTOR_SIZE
            ]
            data_offset = dos_sector_offset(
                data_track,
                data_sector,
            )
            disk[
                data_offset:data_offset + len(chunk)
            ] = chunk
            if len(chunk) < SECTOR_SIZE:
                disk[
                    data_offset + len(chunk):data_offset + SECTOR_SIZE
                ] = b"\x00" * (SECTOR_SIZE - len(chunk))

        first_ts_track, first_ts_sector = ts_addresses[0]
        dos_name = make_unique_dos_filename(
            file["name"], file["directory"], used_dos_names
        )
        catalog_entries.append({
            "ts_track": first_ts_track,
            "ts_sector": first_ts_sector,
            "name": dos_name,
            "locked": file["locked"],
            "sector_count": ts_sector_count + data_sector_count,
        })

    catalog_index = 0
    for catalog_sector in range(15, 0, -1):
        if catalog_index >= len(catalog_entries):
            break

        catalog = bytearray(SECTOR_SIZE)

        for entry_offset in CATALOG_ENTRY_OFFSETS:
            if catalog_index >= len(catalog_entries):
                break
            entry = catalog_entries[catalog_index]
            record = bytearray(b"\xA0" * 35)
            record[0x00] = entry["ts_track"]
            record[0x01] = entry["ts_sector"]
            record[0x02] = 0x82 if entry["locked"] else 0x02
            filename = entry["name"]
            for index in range(30):
                if index < len(filename):
                    record[0x03 + index] = filename[index] | 0x80
                else:
                    record[0x03 + index] = 0xA0
            record[0x21] = entry["sector_count"] & 0xFF
            record[0x22] = (entry["sector_count"] >> 8) & 0xFF
            catalog[entry_offset:entry_offset + 35] = record
            catalog_index += 1

        if catalog_index < len(catalog_entries) and catalog_sector > 1:
            catalog[0x01] = CATALOG_TRACK
            catalog[0x02] = catalog_sector - 1
        else:
            catalog[0x01] = 0
            catalog[0x02] = 0

        catalog_offset = dos_sector_offset(
            CATALOG_TRACK,
            catalog_sector,
        )
        disk[
            catalog_offset:catalog_offset + SECTOR_SIZE
        ] = catalog

    vtoc_offset = dos_sector_offset(CATALOG_TRACK, 0)
    vtoc = bytearray(disk[vtoc_offset:vtoc_offset + SECTOR_SIZE])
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
            vtoc[bitmap_offset:bitmap_offset + 4] = b"\x00\x00\x00\x00"
        elif track_number in allocated_by_track:
            mask = 0xFFFF
            for sector_number in allocated_by_track[track_number]:
                mask &= ~(1 << (15 - sector_number)) & 0xFFFF
            vtoc[bitmap_offset] = (mask >> 8) & 0xFF
            vtoc[bitmap_offset + 1] = mask & 0xFF
            vtoc[bitmap_offset + 2] = 0
            vtoc[bitmap_offset + 3] = 0
        else:
            vtoc[bitmap_offset:bitmap_offset + 4] = b"\xFF\xFF\x00\x00"

    disk[vtoc_offset:vtoc_offset + SECTOR_SIZE] = vtoc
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

    print("Wrote {} bytes to {}".format(len(disk), output))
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
