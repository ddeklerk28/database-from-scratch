"""
Exercise 2: A Pager that manages fixed-size pages.

The Pager is the ONLY thing that touches the file. Everything else (HeapFile,
later B-tree) goes through the Pager's get_page / write_page interface.

This teaches:
- Separating page storage (how pages get to/from disk) from page format
  (how records are arranged within a page)
- Why DBs use fixed-size pages instead of variable-length records
- Page numbers as logical addresses (you don't need to know byte offsets)
"""
import os

# Standard database page size
PAGE_SIZE = 4096


class Pager:
    """
    Manages a file as a sequence of fixed-size pages.

    Pages are numbered 0, 1, 2, ...
    Each page is exactly PAGE_SIZE bytes.

    Only get_page() and write_page() touch the file.
    """

    def __init__(self, path):
        """Open or create a paged file."""
        self.path = path
        if os.path.exists(path):
            self._fh = open(path, "r+b")
            file_size = os.path.getsize(path)
            self._num_pages = file_size // PAGE_SIZE
        else:
            self._fh = open(path, "w+b")
            self._num_pages = 0

    def get_page(self, page_num):
        """
        Read and return a page's data (PAGE_SIZE bytes).

        Returns bytes of length PAGE_SIZE. If the page doesn't exist yet,
        raises IndexError.
        """
        if page_num >= self._num_pages:
            raise IndexError(f"Page {page_num} does not exist")
        offset = page_num * PAGE_SIZE
        self._fh.seek(offset)
        page_bytes = self._fh.read(PAGE_SIZE)
        return page_bytes

    def write_page(self, page_num, data):
        """
        Write data to a page. data must be exactly PAGE_SIZE bytes.

        If page_num doesn't exist yet, allocate it.
        If page_num is in the middle of a gap (e.g., you've written pages 0, 2
        but never 1), that's an error — pages must be allocated in order.
        """
        if len(data) != PAGE_SIZE:
            raise ValueError(f"Data must be exactly {PAGE_SIZE} bytes, got {len(data)} bytes")
        if page_num > self._num_pages:
            raise ValueError(f"Cannot skip pages, please use existing page number, or next available page {self._num_pages}")
        if page_num == self._num_pages:
            self._num_pages += 1

        offset = page_num * PAGE_SIZE
        self._fh.seek(offset)
        self._fh.write(data)

    def allocate_page(self):
        """Allocate a brand new empty page and return its page number."""
        new_page_number = self._num_pages
        offset = new_page_number * PAGE_SIZE
        empty_bytes = b'\x00' * PAGE_SIZE

        self._fh.seek(offset)
        self._fh.write(empty_bytes)
        self._num_pages += 1

        return new_page_number

    def num_pages(self):
        """Return the number of pages currently in the file."""
        return self._num_pages

    def close(self):
        self._fh.flush()
        self._fh.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()

    def __len__(self):
        return self._num_pages

    def __str__(self):
        return f"Pager(path: {self.path}, size: {self._num_pages * PAGE_SIZE} bytes, pages: {self._num_pages})"