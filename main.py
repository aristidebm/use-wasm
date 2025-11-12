import pywasm

pywasm.log.lvl = 1

def main():
    runtime = pywasm.core.Runtime()
    module = runtime.instance_from_file('main.wasm')
    
    # Get memory using the exported_memory method
    memory = runtime.exported_memory(module, 'memory')
    
    # Your text data
    text = b'Hello world\nThis is a test\nwith multiple lines'
    text_size = len(text)
    
    # Write text to WASM memory at offset
    text_offset = 1024
    memory.put(text_offset, bytearray(text))
    
    # Allocate space for output result struct (12 bytes: 3 x u32)
    result_offset = 2048
    
    # Call wc_count(ptr, len, out_result)
    # Your function signature: fn wc_count(ptr: [*]const u8, len: usize, out_result: *WcResult) void
    runtime.invocate(module, 'wc_count', [text_offset, text_size, result_offset])
    
    # Read result struct from memory
    result_bytes = memory.get(result_offset, 12)
    lines = int.from_bytes(result_bytes[0:4], 'little')
    words = int.from_bytes(result_bytes[4:8], 'little')
    bytes_count = int.from_bytes(result_bytes[8:12], 'little')
    
    print(f"Lines: {lines}")
    print(f"Words: {words}")
    print(f"Bytes: {bytes_count}")

if __name__ == "__main__":
    main()
