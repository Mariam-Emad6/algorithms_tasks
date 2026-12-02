import heapq, sys
from collections import Counter

SAMPLE = ("this is a sample text for huffman coding. " * 20 +
          "the quick brown fox jumps over the lazy dog. " * 20 +
          "data structures and algorithms are fun. " * 20)

def build_tree(text):
    freq = Counter(text)
    heap = [[f, i, ch] for i, (ch, f) in enumerate(freq.items())]
    heapq.heapify(heap)
    tie = len(heap)
    while len(heap) > 1:
        f1, _, n1 = heapq.heappop(heap)
        f2, _, n2 = heapq.heappop(heap)
        heapq.heappush(heap, [f1 + f2, tie, (n1, n2)])
        tie += 1
    return heap[0][2] if heap else None

def build_codes(tree):
    codes = {}
    def walk(node, path):
        if isinstance(node, str):
            codes[node] = path or "0"
        else:
            walk(node[0], path + "0")
            walk(node[1], path + "1")
    walk(tree, "")
    return codes

def encode(text, codes):
    return "".join(codes[ch] for ch in text)

def decode(bits, tree):
    out, node = [], tree
    for b in bits:
        node = node[int(b)]
        if isinstance(node, str):
            out.append(node)
            node = tree
    return "".join(out)

def main():
    path = input("file name (Enter = built-in sample): ").strip()
    if path:
        try:
            with open(path, "r", encoding="utf-8") as f:
                text = f.read()
        except OSError:
            print("cannot open", path)
            return
        source = path
    else:
        text, source = SAMPLE, "built-in sample"
    if not text:
        print("empty input")
        return
    tree = build_tree(text)
    codes = build_codes(tree)
    bits = encode(text, codes)
    back = decode(bits, tree)
    original = len(text) * 8
    compressed = len(bits)
    print("source:", source)
    print("characters:", len(text))
    print("distinct symbols:", len(codes))
    print("sample codes:")
    for ch, code in sorted(codes.items(), key=lambda kv: len(kv[1]))[:10]:
        print("  %r -> %s" % (ch, code))
    print("original size:   %d bits (%.1f bytes)" % (original, original / 8))
    print("compressed size: %d bits (%.1f bytes)" % (compressed, compressed / 8))
    print("compression ratio: %.2f%%" % (100.0 * compressed / original))
    print("decode matches original:", back == text)

if __name__ == "__main__":
    main()