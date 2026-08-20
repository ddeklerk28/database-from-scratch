import os
import tempfile
import unittest

from pager import Pager, PAGE_SIZE


class TestPager(unittest.TestCase):
    def setUp(self):
        fd, self.path = tempfile.mkstemp(suffix=".paged")
        os.close(fd)
        os.remove(self.path)  # Pager should create it fresh

    def tearDown(self):
        if os.path.exists(self.path):
            os.remove(self.path)

    def test_pager_starts_empty(self):
        with Pager(self.path) as pager:
            self.assertEqual(pager.num_pages(), 0)

    def test_allocate_page_and_read_back(self):
        with Pager(self.path) as pager:
            # Allocate page 0
            page_num = pager.allocate_page()
            self.assertEqual(page_num, 0)
            self.assertEqual(pager.num_pages(), 1)

            # Read it back (should be all zeros)
            data = pager.get_page(0)
            self.assertEqual(len(data), PAGE_SIZE)
            self.assertEqual(data, b'\x00' * PAGE_SIZE)

    def test_write_and_read_page(self):
        with Pager(self.path) as pager:
            # Create a page full of pattern data
            test_data = b'A' * PAGE_SIZE
            pager.write_page(0, test_data)
            self.assertEqual(pager.num_pages(), 1)

            # Read it back
            data = pager.get_page(0)
            self.assertEqual(data, test_data)

    def test_multiple_pages(self):
        with Pager(self.path) as pager:
            # Write pages 0, 1, 2
            data0 = b'0' * PAGE_SIZE
            data1 = b'1' * PAGE_SIZE
            data2 = b'2' * PAGE_SIZE

            pager.write_page(0, data0)
            pager.write_page(1, data1)
            pager.write_page(2, data2)

            self.assertEqual(pager.num_pages(), 3)

            # Read them back in different order
            self.assertEqual(pager.get_page(2), data2)
            self.assertEqual(pager.get_page(0), data0)
            self.assertEqual(pager.get_page(1), data1)

    def test_pages_persist_after_reopen(self):
        with Pager(self.path) as pager:
            test_data = b'X' * PAGE_SIZE
            pager.write_page(0, test_data)

        # Reopen and verify
        with Pager(self.path) as pager2:
            self.assertEqual(pager2.num_pages(), 1)
            self.assertEqual(pager2.get_page(0), test_data)

    def test_read_nonexistent_page_raises(self):
        with Pager(self.path) as pager:
            with self.assertRaises(IndexError):
                pager.get_page(0)

    def test_write_wrong_size_raises(self):
        with Pager(self.path) as pager:
            with self.assertRaises(ValueError):
                # Try to write too few bytes
                pager.write_page(0, b'short')

            with self.assertRaises(ValueError):
                # Try to write too many bytes
                pager.write_page(0, b'X' * (PAGE_SIZE + 1))

    def test_cannot_skip_pages(self):
        with Pager(self.path) as pager:
            # Write page 0 is OK
            pager.write_page(0, b'0' * PAGE_SIZE)

            # Writing page 2 when page 1 doesn't exist should fail
            with self.assertRaises(ValueError):
                pager.write_page(2, b'2' * PAGE_SIZE)

    def test_allocate_multiple_pages(self):
        with Pager(self.path) as pager:
            page0 = pager.allocate_page()
            page1 = pager.allocate_page()
            page2 = pager.allocate_page()

            self.assertEqual(page0, 0)
            self.assertEqual(page1, 1)
            self.assertEqual(page2, 2)
            self.assertEqual(pager.num_pages(), 3)

    def test_file_size_matches_pages(self):
        with Pager(self.path) as pager:
            pager.allocate_page()
            pager.allocate_page()
            pager.allocate_page()

        # File should be exactly 3 * PAGE_SIZE bytes
        file_size = os.path.getsize(self.path)
        self.assertEqual(file_size, 3 * PAGE_SIZE)


if __name__ == "__main__":
    unittest.main()
