"""
Integration test: SlottedPage (exercise 3) + Pager (exercise 2) combined.

This is the first point in the project where two exercises snap together:
the Pager doesn't know or care that the bytes it's storing are a slotted
page, and the SlottedPage doesn't know or care that it's being persisted
to a file via a Pager. That separation is the point.
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "exercise_2_paging"))

from pager import Pager, PAGE_SIZE as PAGER_PAGE_SIZE  # noqa: E402
from slotted_page import SlottedPage, PAGE_SIZE  # noqa: E402


class TestSlottedPageWithPager(unittest.TestCase):
    def setUp(self):
        assert PAGE_SIZE == PAGER_PAGE_SIZE, (
            "exercise 2 and exercise 3 PAGE_SIZE must match -- "
            "a SlottedPage has to fit in exactly one Pager page"
        )
        fd, self.path = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        os.remove(self.path)

    def tearDown(self):
        if os.path.exists(self.path):
            os.remove(self.path)

    def test_slotted_page_persists_through_pager(self):
        with Pager(self.path) as pager:
            page = SlottedPage.create_empty()
            page.insert(b"alice")
            page.insert(b"a longer record about bob")
            # Pager doesn't know this is a slotted page -- it's just bytes
            pager.write_page(0, page.to_bytes())

        # Reopen the file fresh and read the same page back
        with Pager(self.path) as pager2:
            raw = pager2.get_page(0)
            page2 = SlottedPage(raw)
            self.assertEqual(page2.num_slots(), 2)
            self.assertEqual(page2.read(0), b"alice")
            self.assertEqual(page2.read(1), b"a longer record about bob")

    def test_multiple_pages_each_with_their_own_records(self):
        with Pager(self.path) as pager:
            page_a = SlottedPage.create_empty()
            page_a.insert(b"page a, record 0")
            pager.write_page(0, page_a.to_bytes())

            page_b = SlottedPage.create_empty()
            page_b.insert(b"page b, record 0")
            page_b.insert(b"page b, record 1")
            pager.write_page(1, page_b.to_bytes())

        with Pager(self.path) as pager2:
            reloaded_a = SlottedPage(pager2.get_page(0))
            reloaded_b = SlottedPage(pager2.get_page(1))

            self.assertEqual(reloaded_a.num_slots(), 1)
            self.assertEqual(reloaded_a.read(0), b"page a, record 0")

            self.assertEqual(reloaded_b.num_slots(), 2)
            self.assertEqual(reloaded_b.read(0), b"page b, record 0")
            self.assertEqual(reloaded_b.read(1), b"page b, record 1")


if __name__ == "__main__":
    unittest.main()
