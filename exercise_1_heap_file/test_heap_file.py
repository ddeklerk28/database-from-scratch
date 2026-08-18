import os
import tempfile
import unittest

from heap_file import HeapFile


class TestHeapFile(unittest.TestCase):
    def setUp(self):
        fd, self.path = tempfile.mkstemp(suffix=".heap")
        os.close(fd)
        os.remove(self.path)  # HeapFile should create it fresh

    def tearDown(self):
        if os.path.exists(self.path):
            os.remove(self.path)

    def test_starts_empty(self):
        with HeapFile(self.path) as hf:
            self.assertEqual(len(hf), 0)

    def test_append_and_read_single_record(self):
        with HeapFile(self.path) as hf:
            idx = hf.append(1, "alice", 100.5)
            self.assertEqual(idx, 0)
            self.assertEqual(len(hf), 1)
            record = hf.read(0)
            self.assertEqual(record, (1, "alice", 100.5))

    def test_append_multiple_records_preserves_order(self):
        with HeapFile(self.path) as hf:
            hf.append(1, "alice", 100.5)
            hf.append(2, "bob", 250.0)
            hf.append(3, "carol", 0.0)
            self.assertEqual(len(hf), 3)
            self.assertEqual(hf.read(0), (1, "alice", 100.5))
            self.assertEqual(hf.read(1), (2, "bob", 250.0))
            self.assertEqual(hf.read(2), (3, "carol", 0.0))

    def test_read_out_of_range_raises(self):
        with HeapFile(self.path) as hf:
            hf.append(1, "alice", 100.5)
            with self.assertRaises(Exception):
                hf.read(5)

    def test_update_overwrites_in_place(self):
        with HeapFile(self.path) as hf:
            hf.append(1, "alice", 100.5)
            hf.append(2, "bob", 250.0)
            hf.update(0, 1, "alice", 999.99)
            self.assertEqual(hf.read(0), (1, "alice", 999.99))
            # neighboring record untouched
            self.assertEqual(hf.read(1), (2, "bob", 250.0))
            # update must not change the record count
            self.assertEqual(len(hf), 2)

    def test_data_persists_after_reopen(self):
        with HeapFile(self.path) as hf:
            hf.append(1, "alice", 100.5)
            hf.append(2, "bob", 250.0)

        # brand new HeapFile instance, same path
        with HeapFile(self.path) as hf2:
            self.assertEqual(len(hf2), 2)
            self.assertEqual(hf2.read(0), (1, "alice", 100.5))
            self.assertEqual(hf2.read(1), (2, "bob", 250.0))

    def test_name_longer_than_field_is_truncated_not_crashing(self):
        with HeapFile(self.path) as hf:
            long_name = "x" * 100
            # Shouldn't raise -- either truncate or you may choose to raise
            # a clear ValueError. Adjust this test if you pick the latter.
            try:
                hf.append(1, long_name, 1.0)
            except ValueError:
                pass  # acceptable: explicit rejection of oversized input


if __name__ == "__main__":
    unittest.main()
