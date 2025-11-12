import pywasm
import time

pywasm.log.lvl = 1

def abort_host(_: pywasm.core.Machine, message: int, fileName: int, line: int, column: int) -> list[int]:
    raise RuntimeError()

def date_now_host(_: pywasm.core.Machine) -> float:
    """
    Fournit l'implémentation de Date.now() pour AssemblyScript.
    """
    return time.time() * 1000.0


def main():

    runtime = pywasm.core.Runtime()
    runtime = pywasm.core.Runtime()
    runtime.imports['env'] = {}
    runtime.imports['env']['abort'] = runtime.allocate_func_host(
        pywasm.core.FuncType([pywasm.core.ValType.i32(), pywasm.core.ValType.i32(), pywasm.core.ValType.i32(), pywasm.core.ValType.i32()], []),
        abort_host,
    )
    runtime.imports['env']['Date.now'] = runtime.allocate_func_host(
        pywasm.core.FuncType([], [pywasm.core.ValType.f64()]),
        date_now_host,
    )

    module = runtime.instance_from_file('/tmp/release.wasm')
    
    # Get memory using the exported_memory method
    memory = runtime.exported_memory(module, 'memory')
    
    # Your text data
    text = 'QRLAFAR;CC00009517500000000003;CD25/06;IC951750;DT28062021-074700.000;QT6.00;TBBéton Maigre 3% Ferme D14;GR;PCL500;CL530166;IMER028YT'.encode('utf-8')
    text_size = len(text)
    
    # Write text to WASM memory at offset
    text_offset = 1024
    memory.put(text_offset, bytearray(text))
    
    # Allocate space for output result struct (12 bytes: 3 x u32)
    result_offset = 2048
    
    # Call wc_count(ptr, len, out_result)
    # Your function signature: fn wc_count(ptr: [*]const u8, len: usize, out_result: *WcResult) void
    runtime.invocate(module, 'parseLafarge', [text_offset, text_size, result_offset])
    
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
