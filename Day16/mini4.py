class BatchDataIterator:
    def __init__(self, filename, batch_size=3):
        self.file = open(filename, "r")
        self.batch_size = batch_size

    def __iter__(self):
        return self

    def __next__(self):
        batch = []
        
        # Read N lines for each batch
        for _ in range(self.batch_size):
            line = self.file.readline()
            if line:
                batch.append(line.strip())

        # If no lines were read → stop iteration
        if not batch:
            self.file.close()
            raise StopIteration

        return batch


# ---- Sample Data File for Testing ----
with open("records.txt", "w") as f:
    f.write("Record 1\nRecord 2\nRecord 3\nRecord 4\nRecord 5\nRecord 6\nRecord 7\n")

# ---- Using the BatchDataIterator ----
processor = BatchDataIterator("records.txt", batch_size=2)

print(next(processor))  # ['Record 1', 'Record 2']
print(next(processor))  # ['Record 3', 'Record 4']
print(next(processor))  # ['Record 5', 'Record 6']
print(next(processor))  # ['Record 7']
