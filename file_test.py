class MyFile:
    def __init__(self, path):
        self.path = path
        self.fh = None

    def __enter__(self):
        """Called when entering the 'with' block"""
        print(f"__enter__: opening {self.path}")
        self.fh = open(self.path, "w")
        return self # this is what "as variable" gets assigned

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"__exit__: closing {self.path}")
        if self.fh:
            self.fh.close()
        return False

    def write(self, data):
        self.fh.write(data)


with MyFile("./myfile.txt") as f:
    print("Inside with block")
    f.write("hello")

print("Outside with block")
