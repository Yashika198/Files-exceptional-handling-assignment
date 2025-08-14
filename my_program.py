from memory_profiler import profile

@profile
def create_list():
    my_list = [i for i in range(1_000_000)]
    print(f"List length: {len(my_list)}")
    return my_list

if __name__ == "__main__":
    create_list()
