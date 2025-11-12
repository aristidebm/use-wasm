const std = @import("std");
const wc = @import("wc.zig"); // or include the function inline

pub export fn wc_count(ptr: [*]const u8, len: usize, out_result: *wc.WcResult) void {
    const slice = ptr[0..len];
    const result = wc.wcCount(slice);
    out_result.* = result;
}
