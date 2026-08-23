import unittest

from slotted_page import SlottedPage, PageFullError, PAGE_SIZE, SLOT_SIZE, HEADER_SIZE


class TestSlottedPage(unittest.TestCase):
    def test_empty_page_has_zero_slots(self):
        page = SlottedPage.create_empty()
        self.assertEqual(page.num_slots(), 0)

    def test_insert_and_read_single_record(self):
        page = SlottedPage.create_empty()
        slot = page.insert(b"alice")
        self.assertEqual(slot, 0)
        self.assertEqual(page.read(0), b"alice")

    def test_insert_multiple_records_different_lengths(self):
        page = SlottedPage.create_empty()
        s0 = page.insert(b"alice")
        s1 = page.insert(b"a much longer record about bob")
        s2 = page.insert(b"x")

        self.assertEqual((s0, s1, s2), (0, 1, 2))
        self.assertEqual(page.read(0), b"alice")
        self.assertEqual(page.read(1), b"a much longer record about bob")
        self.assertEqual(page.read(2), b"x")
        self.assertEqual(page.num_slots(), 3)

    def test_free_space_decreases_after_insert(self):
        page = SlottedPage.create_empty()
        initial_free = page.free_space()
        self.assertEqual(initial_free, PAGE_SIZE - HEADER_SIZE)

        page.insert(b"12345")  # 5 bytes of record + SLOT_SIZE for its slot
        self.assertEqual(page.free_space(), initial_free - 5 - SLOT_SIZE)

    def test_insert_raises_when_not_enough_room(self):
        page = SlottedPage.create_empty()
        # A record filling the whole page can't possibly fit -- there's no
        # room left for its slot entry once the record itself is written.
        with self.assertRaises(PageFullError):
            page.insert(b"x" * PAGE_SIZE)

    def test_page_fills_up_over_many_inserts(self):
        page = SlottedPage.create_empty()
        record = b"y" * 500  # 500 bytes + 4-byte slot = 504 bytes per insert
        count = 0
        try:
            for _ in range(100):
                page.insert(record)
                count += 1
        except PageFullError:
            pass
        # Should have fit several but not all 100
        self.assertGreater(count, 0)
        self.assertLess(count, 100)
        # Every inserted record should still be readable
        for i in range(count):
            self.assertEqual(page.read(i), record)

    def test_to_bytes_round_trip(self):
        page = SlottedPage.create_empty()
        page.insert(b"alice")
        page.insert(b"bob")

        raw = page.to_bytes()
        self.assertEqual(len(raw), PAGE_SIZE)

        # Simulate reloading this page from disk later
        reloaded = SlottedPage(raw)
        self.assertEqual(reloaded.num_slots(), 2)
        self.assertEqual(reloaded.read(0), b"alice")
        self.assertEqual(reloaded.read(1), b"bob")

    def test_read_out_of_range_raises(self):
        page = SlottedPage.create_empty()
        page.insert(b"alice")
        with self.assertRaises(Exception):
            page.read(5)


if __name__ == "__main__":
    unittest.main()
