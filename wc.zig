const std = @import("std");

pub const WcResult = struct {
    lines: usize,
    words: usize,
    bytes: usize,
};

/// Count lines, words, and bytes in a string slice.
/// This does NOT perform any I/O — it works entirely in memory.
pub fn wcCount(text: []const u8) WcResult {
    var lines: usize = 0;
    var words: usize = 0;
    const bytes: usize = text.len;

    var in_word = false;

    for (text) |c| {
        if (c == '\n') {
            lines += 1;
        }

        if (std.ascii.isWhitespace(c)) {
            in_word = false;
        } else {
            if (!in_word) {
                words += 1;
                in_word = true;
            }
        }
    }

    return WcResult{
        .lines = lines,
        .words = words,
        .bytes = bytes,
    };
}

