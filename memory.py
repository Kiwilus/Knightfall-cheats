import struct


def get_stack(pid):
    with open(f"/proc/{pid}/stat") as stat_file:
        stat = stat_file.read()
    return int(stat.rsplit(")", 1)[1].split()[25])


def read_int(pid, stack, offset):
    with open(f"/proc/{pid}/mem", "rb", buffering=0) as mem:
        mem.seek(stack + offset)
        return struct.unpack("i", mem.read(4))[0]


def write_int(pid, stack, offset, value):
    with open(f"/proc/{pid}/mem", "r+b", buffering=0) as mem:
        mem.seek(stack + offset)
        mem.write(struct.pack("i", value))
