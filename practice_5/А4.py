STUDENT_NAME = "Ivan Ivanov"


def rle_decode(seq):
    decoded = []
    i = 0
    while i < len(seq):
        if seq[i].isdigit():
            count = int(seq[i])
            decoded.append(seq[i + 1] * count)
            i += 2
        else:
            decoded.append(seq[i])
            i += 1
    return "".join(decoded)


def load_sequences(filename):
    proteins = {}
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip("\r\n")
            if not line:
                continue
            parts = line.split("\t")
            if len(parts) == 3:
                protein_name, organism, encoded_seq = parts
                proteins[protein_name] = (organism, rle_decode(encoded_seq))
    return proteins


def process_commands(commands_file, proteins, output_file):
    separator = "-" * 74
    with open(commands_file, "r", encoding="utf-8") as cmd_f, \
         open(output_file, "w", encoding="utf-8") as out_f:
        
        out_f.write(f"{STUDENT_NAME}\n")
        out_f.write("Genetic Searching\n")
        out_f.write(f"{separator}\n")

        op_num = 1
        for line in cmd_f:
            line = line.strip("\r\n")
            if not line:
                continue
            
            parts = line.split("\t")
            cmd = parts[0]
            num_str = f"{op_num:03d}"

            if cmd == "search":
                query_seq = rle_decode(parts[1])
                out_f.write(f"{num_str}   search   {query_seq}\n")
                out_f.write(f"{'organism':<30}protein\n")
                
                found = False
                for prot_name, (org, seq) in proteins.items():
                    if query_seq in seq:
                        out_f.write(f"{org:<30}{prot_name}\n")
                        found = True
                if not found:
                    out_f.write("NOT FOUND\n")

            elif cmd == "diff":
                p1, p2 = parts[1], parts[2]
                out_f.write(f"{num_str}   diff   {p1}   {p2}\n")
                out_f.write("amino-acids difference:\n")
                
                missing = [p for p in (p1, p2) if p not in proteins]
                if missing:
                    out_f.write(f"MISSING: {', '.join(missing)}\n")
                else:
                    seq1 = proteins[p1][1]
                    seq2 = proteins[p2][1]
                    min_len = min(len(seq1), len(seq2))
                    diff_count = sum(1 for i in range(min_len) if seq1[i] != seq2[i])
                    diff_count += abs(len(seq1) - len(seq2))
                    out_f.write(f"{diff_count}\n")

            elif cmd == "mode":
                p_name = parts[1]
                out_f.write(f"{num_str}   mode   {p_name}\n")
                out_f.write("amino-acid occurs:\n")
                
                if p_name not in proteins:
                    out_f.write(f"MISSING: {p_name}\n")
                else:
                    seq = proteins[p_name][1]
                    counts = {}
                    for char in seq:
                        counts[char] = counts.get(char, 0) + 1
                    best_aa, max_count = min(counts.items(), key=lambda x: (-x[1], x[0]))
                    out_f.write(f"{best_aa:<15}{max_count}\n")

            out_f.write(f"{separator}\n")
            op_num += 1


if __name__ == "__main__":
    proteins_data = load_sequences("sequences.txt")
    process_commands("commands.txt", proteins_data, "genedata.txt")
    print("Готово! Результат записан в genedata.txt")

