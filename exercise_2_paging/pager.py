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
        # TODO:
        #  1. bounds-check: page_num must be < self._num_pages
        #  2. seek to page_num * PAGE_SIZE
        #  3. read PAGE_SIZE bytes
        #  4. return as bytes
        raise NotImplementedError

    def write_page(self, page_num, data):
        """
        Write data to a page. data must be exactly PAGE_SIZE bytes.

        If page_num doesn't exist yet, allocate it.
        If page_num is in the middle of a gap (e.g., you've written pages 0, 2
        but never 1), that's an error — pages must be allocated in order.
        """
        # TODO:
        #  1. bounds-check: data must be exactly PAGE_SIZE bytes
        #  2. if page_num > self._num_pages, raise an error (can't skip pages)
        #  3. if page_num == self._num_pages, you're allocating a new page
        #     (increment self._num_pages)
        #  4. seek to page_num * PAGE_SIZE
        #  5. write all PAGE_SIZE bytes
        raise NotImplementedError

    def allocate_page(self):
        """Allocate a brand new empty page and return its page number."""
        # TODO: this is a convenience method.
        #  1. figure out what the new page number will be (== current _num_pages)
        #  2. write an empty page at that location
        #  3. increment _num_pages
        #  4. return the page number
        # Hint: an empty page is just PAGE_SIZE zero bytes
        raise NotImplementedError

    def num_pages(self):
        """Return the number of pages currently in the file."""
        # TODO: just return self._num_pages
        raise NotImplementedError

    def close(self):
        # TODO: flush and close the file handle
        raise NotImplementedError

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()
