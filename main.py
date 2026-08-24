from exercise_1_heap_file.heap_file import HeapFile
from exercise_2_paging.pager import Pager
from exercise_3_slotted_pages.slotted_page import SlottedPage, PAGE_SIZE


def exec_exercise_1():
    # Example usage of HeapFile
    with HeapFile("test.heap") as hf:
        hf._read_header()
        print(len(hf))
        print(hf._offset_for(5))
        # Append records
        idx1 = hf.append(1, "Alice", 1000.50)
        idx2 = hf.append(2, "Bob", 2500.75)

        # Read records back
        record = hf.read(idx1)
        print(f"Record at {idx1}: {record}")

        # Update a record
        hf.update(idx1, 1, "Alice Smith", 1500.00)

        # Check file size
        print(f"Total records: {len(hf)}")

def exec_exercise_2():
    # Example usage of Pager
    with Pager("test.pager") as pager:
        print(pager)

        page_data = b'X' * PAGE_SIZE
        pager.write_page(0, page_data)
        print(pager)

        page_data = b'Y' * PAGE_SIZE
        pager.write_page(1, page_data)
        print(pager)


def exec_exercise_3():
    # Test SlottedPage creation
    page = SlottedPage.create_empty()
    print(f"header contents: {page._read_header()}")
    print(f"num_slots: {page.num_slots()}")
    print(f"free space: {page.free_space()}")

    # Some test records
    record1 = b'Hello'
    record2 = b'World!'

    slot1 = page.insert(record1)
    slot2 = page.insert(record2)

    print(f"read slot: {page._read_slot(slot1)}")
    print(f"read slot: {page._read_slot(slot2)}")

    print(f"header contents: {page._read_header()}")
    print(f"num_slots: {page.num_slots()}")
    print(f"free space: {page.free_space()}")
    print(f"bytes: {page.to_bytes()}")

    read_record1 = page.read(slot1)
    print(f"read_record1: {read_record1}")


def main():
    # exec_exercise_1()
    # exec_exercise_2()
    exec_exercise_3()

if __name__ == "__main__":
    main()
