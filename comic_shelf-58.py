# === Stage 58: Кэш отчётов ===
# Project: ComicShelf
import hashlib
import json
import os
import time


class ReportCache:
    """File-backed cache for heavy report results with invalidation on data change."""

    def __init__(self, cache_dir, name, key_fn):
        self.cache_dir = cache_dir
        self.name = name
        self.key_fn = key_fn
        self._path = os.path.join(cache_dir, f"{name}.json")
        self._meta_path = os.path.join(cache_dir, f"{name}.meta.json")

    def _hash(self, key):
        return hashlib.sha256(key.encode("utf-8")).hexdigest()

    def _load_meta(self):
        if not os.path.exists(self._meta_path):
            return {}
        with open(self._meta_path, "r", encoding="utf-8") as fh:
            return json.load(fh)

    def _save_meta(self, meta):
        os.makedirs(self.cache_dir, exist_ok=True)
        with open(self._meta_path, "w", encoding="utf-8") as fh:
            json.dump(meta, fh, indent=2, sort_keys=True)

    def get(self, key, compute):
        digest = self._hash(self.key_fn(key))
        meta = self._load_meta()
        cached = meta.get(digest)
        if cached and cached["hash"] == digest:
            return cached["value"]
        value = compute(key)
        meta[digest] = {"hash": digest, "value": value, "ts": time.time()}
        self._save_meta(meta)
        return value

    def invalidate(self):
        if os.path.exists(self._path):
            os.remove(self._path)
        if os.path.exists(self._meta_path):
            os.remove(self._meta_path)


class ReportRegistry:
    """Registry that stores and serves cached heavy report results."""

    def __init__(self, cache_dir):
        self._cache_dir = cache_dir
        self._entries = {}

    def register(self, name, compute):
        self._entries[name] = compute
        return ReportCache(self._cache_dir, name, lambda key: key)

    def cached(self, name, key):
        return self._entries[name].get(key, self._entries[name].compute)

    def invalidate(self, name=None):
        if name is None:
            self._entries.clear()
        else:
            self._entries[name].invalidate()
