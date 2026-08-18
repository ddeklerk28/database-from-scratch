"""
Exercise 1: fixed-length record heap file.

Fill in the TODOs. See README.md for the file layout and hints.
"""
import os
import struct

# One record: id (uint32), name (32-byte fixed string), balance (float64)
RECORD_FORMAT = "<I32sd"
RECORD_SIZE = struct.calcsize(RECORD_FORMAT)

# File header: 4-byte magic + uint32 record count
HEADER_FORMAT = "<4sI"
HEADER_SIZE = struct.calcsize(HEADER_FORMAT)
MAGIC = b"HEAP"


class HeapFile:
    """A file of fixed-length records with append and read-by-index."""

    def __init__(self, path):
        self.path = path
        if os.path.exists(path):
            self._fh = open(path, "r+b")
        else:
            self._fh = open(path, "w+b")
            header = struct.pack(HEADER_FORMAT, MAGIC, 0)
            self._fh.write(header)

    def _read_header(self):
        """Return (magic, record_count) from the start of the file."""
        self._fh.seek(0)
        header_bytes = self._fh.read(HEADER_SIZE)
        header = struct.unpack(HEADER_FORMAT, header_bytes)
        if header[0] != MAGIC:
            raise ValueError(f"Invalid heap file: expected magic {MAGIC}, got {header[0]}")
        return header

    def _write_record_count(self, count):
        """Update just the record_count field in the header, in place."""
        self._fh.seek(4)
        new_count_bytes = struct.pack('<I', count)
        self._fh.write(new_count_bytes)

    def __len__(self):
        """Number of records currently stored."""
        header = self._read_header()
        return header[1]

    def _offset_for(self, index):
        """Byte offset in the file where record `index` starts."""
        return HEADER_SIZE + index * RECORD_SIZE

    def append(self, id, name, balance):
        """Append a new record. Returns the index it was stored at."""
        new_index = len(self)

        # current count will serve as the next available index
        # we are reusing update to keep logic dry
        self.update(new_index, id, name, balance)
        self._write_record_count(new_index + 1)

        return new_index

    def read(self, index):
        """Read the record at `index`. Returns (id, name, balance)."""
        if index < 0 or index >= len(self):
            raise ValueError(f"Index out of bounds: needs to be between 0 and {len(self) - 1}")

        byte_offset = self._offset_for(index)
        self._fh.seek(byte_offset)
        record_bytes = self._fh.read(RECORD_SIZE)
        user_id, name_bytes, balance = struct.unpack(RECORD_FORMAT, record_bytes)

        name = name_bytes.decode().rstrip('\x00')

        return (user_id, name, balance)

    def update(self, index, id, name, balance):
        """Overwrite the record at `index` in place."""
        record_offset = self._offset_for(index)
        record_bytes = struct.pack(RECORD_FORMAT, id, name.encode(), balance)

        self._fh.seek(record_offset)
        self._fh.write(record_bytes)

    def close(self):
        # TODO: flush and close the file handle
        raise NotImplementedError

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self._fh.close()
