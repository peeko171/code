export default {
  async fetch(request, env) {
    async function cloudinarySignature(params, apiSecret) {
      const canonical = Object.keys(params)
        .sort()
        .map((key) => `${key}=${params[key]}`)
        .join('&');

      const data = new TextEncoder().encode(canonical + apiSecret);
      const digest = await crypto.subtle.digest('SHA-1', data);

      return [...new Uint8Array(digest)]
        .map((byte) => byte.toString(16).padStart(2, '0'))
        .join('');
    }

    function collectPublicIds(value, ids = new Set()) {
      if (!value || typeof value !== 'object') return ids;

      if (typeof value.public_id === 'string') {
        ids.add(value.public_id);
      }

      if (Array.isArray(value)) {
        for (const item of value) collectPublicIds(item, ids);
      } else {
        for (const item of Object.values(value)) {
          collectPublicIds(item, ids);
        }
      }

      return ids;
    }

    async function deleteCloudinaryRawAsset(publicId) {
      const timestamp = Math.floor(Date.now() / 1000);
      const params = { public_id: publicId, timestamp };

      const form = new FormData();
      form.append('public_id', publicId);
      form.append('timestamp', String(timestamp));
      form.append('api_key', env.CLOUDINARY_API_KEY);
      form.append(
        'signature',
        await cloudinarySignature(params, env.CLOUDINARY_API_SECRET)
      );

      const response = await fetch(
        `https://api.cloudinary.com/v1_1/${env.CLOUDINARY_CLOUD_NAME}/raw/destroy`,
        { method: 'POST', body: form }
      );

      if (!response.ok) {
        throw new Error(`Cloudinary delete HTTP ${response.status}`);
      }

      const result = await response.json();

      if (result.result !== 'ok' && result.result !== 'not found') {
        throw new Error(`Cloudinary delete failed: ${result.result}`);
      }
    }

    const defaultOrigin = 'https://' + ['peeko171', 'github', 'io'].join('.');
    const allowedOrigin = env.ALLOWED_ORIGIN || defaultOrigin;

    const corsHeaders = {
      'Access-Control-Allow-Origin': allowedOrigin,
      'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type',
    };

    const jsonResponse = (data, status = 200) =>
      new Response(JSON.stringify(data), {
        status,
        headers: {
          ...corsHeaders,
          'Content-Type': 'application/json',
        },
      });

    if (request.method === 'OPTIONS') {
      return new Response(null, { headers: corsHeaders });
    }

    const url = new URL(request.url);
    const cloudinaryUploadUrl =
      `https://api.cloudinary.com/v1_1/${env.CLOUDINARY_CLOUD_NAME}/raw/upload`;

    // GET /saves?game=pokemon
    if (request.method === 'GET' && url.pathname === '/saves') {
      const gameKey = (url.searchParams.get('game') || 'default')
        .toLowerCase()
        .replace(/[^a-z0-9_-]/g, '_');

      try {
        const row = await env.gba
          .prepare('SELECT record FROM app_state WHERE id = 1')
          .first();

        const record = row ? JSON.parse(row.record) : {};
        let gameRecord = {};

        if (record.games && record.games[gameKey]) {
          gameRecord = record.games[gameKey];
        } else if (
          gameKey === 'pokemon' &&
          (record.peeko ||
            record.peeki ||
            record.peeko_auto ||
            record.peeki_auto)
        ) {
          gameRecord = {
            peeko: record.peeko || null,
            peeki: record.peeki || null,
            peeko_auto: record.peeko_auto || null,
            peeki_auto: record.peeki_auto || null,
            peeko_history: record.peeko_history || [],
            peeki_history: record.peeki_history || [],
            peeko_auto_history: record.peeko_auto_history || [],
            peeki_auto_history: record.peeki_auto_history || [],
          };
        }

        return jsonResponse(gameRecord);
      } catch (err) {
        return jsonResponse({ error: err.message }, 500);
      }
    }

    // POST /save
    if (request.method === 'POST' && url.pathname === '/save') {
      try {
        const formData = await request.formData();
        const rawSlot = formData.get('slot');
        const password = formData.get('password');

        const isAuto =
          formData.get('auto') === 'true' ||
          rawSlot === 'peeko_auto' ||
          rawSlot === 'peeki_auto';

        const baseSlot =
          rawSlot === 'peeko' || rawSlot === 'peeko_auto'
            ? 'peeko'
            : rawSlot === 'peeki' || rawSlot === 'peeki_auto'
              ? 'peeki'
              : null;

        const gameKey = (formData.get('gameKey') || 'default')
          .toLowerCase()
          .replace(/[^a-z0-9_-]/g, '_');

        const note = (formData.get('note') || '')
          .toString()
          .trim()
          .slice(0, 60);

        const file = formData.get('file');

        if (!file || !baseSlot) {
          return jsonResponse(
            { error: 'Invalid slot or missing save file.' },
            400
          );
        }

        const expectedPwd =
          baseSlot === 'peeko' ? env.PWD_PEEKO : env.PWD_PEEKI;

        if (!expectedPwd || password !== expectedPwd) {
          return jsonResponse({ error: 'Incorrect password.' }, 401);
        }

        if (
          !env.CLOUDINARY_API_KEY ||
          !env.CLOUDINARY_API_SECRET ||
          !env.CLOUDINARY_CLOUD_NAME
        ) {
          return jsonResponse(
            { error: 'Cloudinary credentials are not configured.' },
            500
          );
        }

        const targetSlot = isAuto ? `${baseSlot}_auto` : baseSlot;
        const maxHistory = isAuto ? 5 : 15;

        // Signed Cloudinary upload. No unsigned upload preset is used.
        const timestamp = Math.floor(Date.now() / 1000);
        const tags =
          `${targetSlot},${baseSlot},${gameKey}` +
          (isAuto ? ',autosave' : '');

        const uploadParams = { tags, timestamp };
        const cloudForm = new FormData();

        cloudForm.append(
          'file',
          file,
          `${gameKey}_${targetSlot}_${Date.now()}.state`
        );
        cloudForm.append('tags', tags);
        cloudForm.append('timestamp', String(timestamp));
        cloudForm.append('api_key', env.CLOUDINARY_API_KEY);
        cloudForm.append(
          'signature',
          await cloudinarySignature(
            uploadParams,
            env.CLOUDINARY_API_SECRET
          )
        );

        const uploadRes = await fetch(cloudinaryUploadUrl, {
          method: 'POST',
          body: cloudForm,
        });

        if (!uploadRes.ok) {
          throw new Error(`Cloudinary upload HTTP ${uploadRes.status}`);
        }

        const uploadData = await uploadRes.json();

        const row = await env.gba
          .prepare('SELECT record FROM app_state WHERE id = 1')
          .first();

        const currentRecord = row ? JSON.parse(row.record) : {};

        if (!currentRecord.games) {
          currentRecord.games = {};
        }

        if (!currentRecord.games[gameKey]) {
          currentRecord.games[gameKey] = {};

          if (gameKey === 'pokemon') {
            if (currentRecord.peeko) {
              currentRecord.games.pokemon.peeko = currentRecord.peeko;
            }
            if (currentRecord.peeki) {
              currentRecord.games.pokemon.peeki = currentRecord.peeki;
            }
          }
        }

        const nowIso = new Date().toISOString();
        const finalNote = note || (isAuto ? 'Auto-Save' : '');

        const newEntry = {
          url: uploadData.secure_url,
          public_id: uploadData.public_id,
          updatedAt: nowIso,
          auto: isAuto,
          ...(finalNote ? { note: finalNote } : {}),
        };

        const gameObj = currentRecord.games[gameKey];
        const historyKey = `${targetSlot}_history`;
        const existingHistory = Array.isArray(gameObj[historyKey])
          ? gameObj[historyKey]
          : [];

        const rawPrev = gameObj[targetSlot];
        const prevLatest =
          typeof rawPrev === 'string'
            ? rawPrev
              ? { url: rawPrev }
              : null
            : rawPrev;

        if (
          prevLatest &&
          prevLatest.url &&
          !existingHistory.some(
            (entry) => entry && entry.url === prevLatest.url
          )
        ) {
          existingHistory.unshift(prevLatest);
        }

        gameObj[targetSlot] = newEntry;

        const allEntries = [newEntry, ...existingHistory];
        const retainedEntries = allEntries.slice(0, maxHistory);
        const retainedIds = new Set(
          retainedEntries
            .map((entry) => entry?.public_id)
            .filter(Boolean)
        );

        const evictedEntries = allEntries
          .slice(maxHistory)
          .filter(
            (entry) =>
              entry?.public_id && !retainedIds.has(entry.public_id)
          );

        gameObj[historyKey] = retainedEntries;

        const writeResult = await env.gba
          .prepare(`
            INSERT INTO app_state (id, record)
            VALUES (1, ?)
            ON CONFLICT(id) DO UPDATE SET record = excluded.record
          `)
          .bind(JSON.stringify(currentRecord))
          .run();

        if (!writeResult.success) {
          throw new Error('D1 update failed');
        }

        // Delete only evicted assets that are no longer referenced in D1.
        const stillReferencedIds = collectPublicIds(currentRecord);
        const idsToDelete = new Set(
          evictedEntries
            .map((entry) => entry.public_id)
            .filter((publicId) => !stillReferencedIds.has(publicId))
        );

        for (const publicId of idsToDelete) {
          try {
            await deleteCloudinaryRawAsset(publicId);
          } catch (err) {
            // The save succeeded; failed deletion leaves an unused asset.
            console.error('Cloudinary cleanup failed:', publicId, err);
          }
        }

        return jsonResponse({ entry: newEntry, gameRecord: gameObj });
      } catch (err) {
        return jsonResponse({ error: err.message }, 500);
      }
    }

    return new Response('Not Found', {
      status: 404,
      headers: corsHeaders,
    });
  },
};
