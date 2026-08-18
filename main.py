from exercise_1_heap_file.heap_file import HeapFile

def main():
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
if __name__ == "__main__":
    main()
