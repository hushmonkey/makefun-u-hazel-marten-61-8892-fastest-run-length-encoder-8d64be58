import os
import sys


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    # Allow an explicit input path argument; otherwise the only file in indir.
    if len(sys.argv) > 1:
        inpath = sys.argv[1]
    else:
        name = None
        for f in os.listdir(indir):
            if f.endswith(".in"):
                name = f
                break
        if name is None:
            return
        inpath = os.path.join(indir, name)

    with open(inpath, "rb") as fh:
        data = fh.read()

    n = len(data)
    # Strip a single line end (LF, CRLF or none); never count it as a run.
    if n and data[n - 1] == 10:  # \n
        n -= 1
        if n and data[n - 1] == 13:  # \r
            n -= 1
    data = data[:n]

    out = bytearray()
    append = out.append
    extend = out.extend
    i = 0
    while i < n:
        c = data[i]
        if i + 1 < n and data[i + 1] == c:
            j = i + 2
            while j < n and data[j] == c:
                j += 1
            append(c)
            extend(str(j - i).encode("ascii"))
            i = j
        else:
            # run of length 1
            append(c)
            extend(b"1")
            i += 1

    ident = os.path.basename(inpath)
    if ident.endswith(".in"):
        ident = ident[:-3]
    try:
        os.makedirs(outdir, exist_ok=True)
    except OSError:
        pass
    with open(os.path.join(outdir, ident + ".out"), "wb") as fh:
        fh.write(out)
        fh.write(b"\n")


main()
