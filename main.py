from exercise_1_heap_file.heap_file import HeapFile
from exercise_2_paging.pager import Pager, PAGE_SIZE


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
def main():
    # exec_exercise_1()
    exec_exercise_2()

if __name__ == "__main__":
    main()
