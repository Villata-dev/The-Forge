import zlib
class SaveSerializer:
    def compress_world_blob(self, raw_bytes): return zlib.compress(raw_bytes)
    def decompress_world_blob(self, blob): return zlib.decompress(blob)
