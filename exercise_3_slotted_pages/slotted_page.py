"""
Exercise 3: Slotted pages — variable-length records inside a fixed-size page.

A SlottedPage wraps ONE page's worth of bytes (PAGE_SIZE, same as exercise 2's
Pager) and manages variable-length records inside it via a slot array.

Layout of one page:

    [ header: num_slots, free_space_start ]
    [ record 0 bytes ][ record 1 bytes ][ record 2 bytes ] -->  (grows forward)
                        ... free space ...
    <-- [ slot 2 ][ slot 1 ][ slot 0 ]                          (grows backward)
                                                    ends at PAGE_SIZE

Records grow forward from just after the header. Slots grow backward from
the end of the page. Free space is whatever's left in the middle. A record's
"address" within the page is just its slot number -- the slot indirection is
what lets each record be variable length while still having a fixed-size
"pointer" to it.

(Real engines like Postgres do this with the two growth directions swapped,
but the core idea -- two arrays growing toward each other, free space in the
middle -- is the same.)
"""
import struct

# Must match exercise 2's Pager.PAGE_SIZE -- a SlottedPage IS one page.
PAGE_SIZE = 4096

# Page header: num_slots (uint16), free_space_start (uint16)
HEADER_FORMAT = "<HH"
HEADER_SIZE = struct.calcsize(HEADER_FORMAT)

# Each slot: record_offset (uint16), record_length (uint16)
SLOT_FORMAT = "<HH"
SLOT_SIZE = struct.calcsize(SLOT_FORMAT)


class PageFullError(Exception):
    """Raised when a page doesn't have room for a new record."""


class SlottedPage:
    def __init__(self, data):
        """Wrap existing page bytes (e.g. from Pager.get_page())."""
        assert len(data) == PAGE_SIZE, f"expected {PAGE_SIZE} bytes, got {len(data)}"
        self._data = bytearray(data)

    @classmethod
    def create_empty(cls):
        """Create a brand new empty page."""
        page = SlottedPage(bytearray(PAGE_SIZE))
        page._write_header(0, HEADER_SIZE)
        return page

    def _read_header(self):
        """Return (num_slots, free_space_start)."""
        num_slots, free_space_offset = struct.unpack(HEADER_FORMAT, self._data[0:HEADER_SIZE])
        return num_slots, free_space_offset

    def _write_header(self, num_slots, free_space_offset):
        new_header_bytes = struct.pack(HEADER_FORMAT, num_slots, free_space_offset)
        self._data[0:HEADER_SIZE] = new_header_bytes

    def num_slots(self):
        """How many records are currently stored in this page."""
        header = self._read_header()
        return header[0]

    def _slot_byte_offset(self, slot_number):
        """
        Byte offset in the page where slot `slot_number`'s (offset, length)
        entry lives
        """
        return PAGE_SIZE - (slot_number + 1) * SLOT_SIZE

    def _read_slot(self, slot_number):
        """Return (record_offset, record_length) for a given slot number."""
        if slot_number >= self.num_slots():
            raise IndexError(f"slot number {slot_number} does not exist yet")

        offset = self._slot_byte_offset(slot_number)
        slot_bytes = self._data[offset:offset+SLOT_SIZE]

        record_offset, record_length = struct.unpack(SLOT_FORMAT, slot_bytes)
        return record_offset, record_length

    def free_space(self):
        """
        How many bytes are currently free (between the end of record data
        and the start of the slot array) -- BEFORE accounting for a new
        record you might be about to insert.
        """
        num_slots, free_space_offset = self._read_header()
        return PAGE_SIZE - (num_slots * SLOT_SIZE) - free_space_offset

    def insert(self, record_bytes):
        """
        Insert a variable-length record (raw bytes -- packing/unpacking
        whatever's inside is the caller's job, this class doesn't care).

        Returns the new record's slot number.
        Raises PageFullError if there isn't room for the record AND its
        new slot entry.
        """
        required_space = len(record_bytes) + SLOT_SIZE
        if self.free_space() < required_space:
            raise PageFullError(f"Not enough space to insert new record")

        num_slots, free_space_offset = self._read_header()

        record_offset = free_space_offset
        record_length = len(record_bytes)
        record_slot_number = num_slots

        slot_bytes = struct.pack(SLOT_FORMAT, record_offset, record_length)
        slot_byte_offset = self._slot_byte_offset(record_slot_number)

        self._data[slot_byte_offset:slot_byte_offset+SLOT_SIZE] = slot_bytes
        self._data[record_offset:record_offset + record_length] = record_bytes

        free_space_offset += record_length
        num_slots += 1
        self._write_header(num_slots, free_space_offset)

        return record_slot_number

    def read(self, slot_number):
        """Return the raw bytes stored at `slot_number`."""
        # TODO:
        #  1. offset, length = self._read_slot(slot_number)
        #  2. return bytes(self._data[offset:offset + length])
        raise NotImplementedError

    def to_bytes(self):
        """Return the full PAGE_SIZE page as immutable bytes."""
        return bytes(self._data)
