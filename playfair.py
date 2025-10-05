import argparse
from typing import List, Tuple

def prepare_square(key: str, alphabet: str="ABCDEFGHIKLMNOPQRSTUVWXYZ") -> List[List[str]]:
    key = "".join(ch for ch in key.upper() if ch.isalpha())
    seen = set(); seq = []
    for ch in key + alphabet:
        if ch not in seen and ch.isalpha():
            seen.add(ch); seq.append(ch)
    if len(seq) != 25:
        raise ValueError("Alphabet must yield 25 unique letters.")
    return [seq[i:i+5] for i in range(0, 25, 5)]

def loc(square: List[List[str]], ch: str) -> Tuple[int,int]:
    for r in range(5):
        for c in range(5):
            if square[r][c] == ch:
                return r,c
    raise ValueError(f"{ch} not in square")

def clean_text(text: str) -> str:
    return "".join(ch for ch in text.upper() if ch.isalpha()).replace("J","I")

def make_bigrams(text: str, filler: str="X"):
    t = clean_text(text)
    out=[]; i=0
    while i < len(t):
        a=t[i]; b=t[i+1] if i+1<len(t) else None
        if b is None or a==b:
            out.append((a,filler)); i+=1
        else:
            out.append((a,b)); i+=2
    return out

def encode_pair(a: str, b: str, sq, enc=True):
    ra,ca=loc(sq,a); rb,cb=loc(sq,b)
    if ra==rb:
        return (sq[ra][(ca+1)%5], sq[rb][(cb+1)%5]) if enc else (sq[ra][(ca-1)%5], sq[rb][(cb-1)%5])
    if ca==cb:
        return (sq[(ra+1)%5][ca], sq[(rb+1)%5][cb]) if enc else (sq[(ra-1)%5][ca], sq[(rb-1)%5][cb])
    return (sq[ra][cb], sq[rb][ca])

def playfair_encrypt(plaintext: str, key: str) -> str:
    sq = prepare_square(key)
    out=[]
    for a,b in make_bigrams(plaintext):
        ea,eb = encode_pair(a,b,sq,True)
        out.append(ea+eb)
    return "".join(out)

def playfair_decrypt(ciphertext: str, key: str) -> str:
    sq = prepare_square(key)
    t = clean_text(ciphertext)
    if len(t)%2!=0:
        raise ValueError("Ciphertext length must be even.")
    out=[]
    for i in range(0,len(t),2):
        a,b = t[i], t[i+1]
        da,db = encode_pair(a,b,sq,False)
        out.append(da+db)
    return "".join(out)

def main():
    ap = argparse.ArgumentParser(description="Playfair bigram cipher")
    ap.add_argument("mode", choices=["encrypt","decrypt"])
    ap.add_argument("--text", required=True)
    ap.add_argument("--key", required=True)
    args = ap.parse_args()
    if args.mode=="encrypt":
        print(playfair_encrypt(args.text, args.key))
    else:
        print(playfair_decrypt(args.text, args.key))

if __name__ == "__main__":
    main()
