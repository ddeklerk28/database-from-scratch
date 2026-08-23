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
        # TODO: read the header, return num_slots
        raise NotImplementedError

    def _slot_byte_offset(self, slot_number):
        """
        Byte offset in the page where slot `slot_number`'s (offset, length)
        entry lives.

        Slot 0 is the LAST SLOT_SIZE bytes of the page. Slot 1 is right
        before it. In general slot i occupies:
            [ PAGE_SIZE - (i+1)*SLOT_SIZE : PAGE_SIZE - i*SLOT_SIZE ]
        """
        return PAGE_SIZE - (slot_number + 1) * SLOT_SIZE

    def _read_slot(self, slot_number):
        """Return (record_offset, record_length) for a given slot number."""
        # TODO:
        #  1. bounds-check: slot_number must be < self.num_slots()
        #  2. offset = self._slot_byte_offset(slot_number)
        #  3. unpack SLOT_FORMAT from self._data[offset:offset+SLOT_SIZE]
        raise NotImplementedError

    def free_space(self):
        """
        How many bytes are currently free (between the end of record data
        and the start of the slot array) -- BEFORE accounting for a new
        record you might be about to insert.
        """
        # TODO:
        #  num_slots, free_space_start = self._read_header()
        #  slot_array_start = PAGE_SIZE - num_slots * SLOT_SIZE
        #  return slot_array_start - free_space_start
        raise NotImplementedError

    def insert(self, record_bytes):
        """
        Insert a variable-length record (raw bytes -- packing/unpacking
        whatever's inside is the caller's job, this class doesn't care).

        Returns the new record's slot number.
        Raises PageFullError if there isn't room for the record AND its
        new slot entry.
        """
        # TODO:
        #  1. required = len(record_bytes) + SLOT_SIZE
        #     (you need room for the record itself AND the new slot pointing
        #     to it -- both eat into free_space)
        #  2. if self.free_space() < required: raise PageFullError(...)
        #  3. num_slots, free_space_start = self._read_header()
        #  4. write record_bytes into self._data starting at free_space_start
        #  5. this record's slot number is `num_slots` (the count BEFORE
        #     incrementing) -- write a slot entry (free_space_start, len(record_bytes))
        #     at self._slot_byte_offset(num_slots)
        #  6. update the header: free_space_start += len(record_bytes),
        #     num_slots += 1
        #  7. return the new slot number
        raise NotImplementedError

    def read(self, slot_number):
        """Return the raw bytes stored at `slot_number`."""
        # TODO:
        #  1. offset, length = self._read_slot(slot_number)
        #  2. return bytes(self._data[offset:offset + length])
        raise NotImplementedError

    def to_bytes(self):
        """Return the full PAGE_SIZE page as immutable bytes."""
        # TODO: return bytes(self._data)
        raise NotImplementedError
