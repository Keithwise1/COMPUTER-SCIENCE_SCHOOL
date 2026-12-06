from collections import defaultdict

class CFG:
    def __init__(self):
        self.rules = defaultdict(list)
        self.non_terminals = set()
        self.terminals = set()

    def add_rule(self, lhs, rhs):
        self.rules[lhs].append(rhs)
        self.non_terminals.add(lhs)
        for sym in rhs:
            if not sym.isupper() and (sym.isalpha() or sym.isdigit()):
                self.terminals.add(sym)

    def remove_epsilon(self):
        nullable = set()
        for nt, prods in self.rules.items():
            for p in prods:
                if p == ['ε']:
                    nullable.add(nt)

        for nt in list(self.rules.keys()):
            new_prods = []
            for prod in self.rules[nt]:
                if any(sym in nullable for sym in prod):
                    indexes = [i for i, sym in enumerate(prod) if sym in nullable]
                    for i in range(1, 2 ** len(indexes)):
                        combo = list(prod)
                        for j in range(len(indexes)):
                            if (i >> j) & 1:
                                combo[indexes[j]] = None
                        combo = [x for x in combo if x]
                        if combo and combo not in new_prods:
                            new_prods.append(combo)
            self.rules[nt].extend(new_prods)

        for nt in list(self.rules.keys()):
            self.rules[nt] = [p for p in self.rules[nt] if p != ['ε']]

    def remove_unit(self):
        unit_pairs = []
        for A in self.rules:
            for prod in self.rules[A]:
                if len(prod) == 1 and prod[0] in self.non_terminals:
                    unit_pairs.append((A, prod[0]))

        for A, B in unit_pairs:
            self.rules[A].remove([B])
            for prod in self.rules[B]:
                if prod not in self.rules[A]:
                    self.rules[A].append(prod)

    def binarize(self):
        new_rules = defaultdict(list)
        counter = 1
        for lhs in self.rules:
            for rhs in self.rules[lhs]:
                if len(rhs) <= 2:
                    new_rules[lhs].append(rhs)
                else:
                    prev = rhs[0]
                    for i in range(1, len(rhs) - 1):
                        new_sym = f"X{counter}"
                        counter += 1
                        new_rules[lhs].append([prev, new_sym])
                        lhs = new_sym
                        prev = rhs[i]
                    new_rules[lhs].append([prev, rhs[-1]])
        self.rules = new_rules

    def convert_to_cnf(self):
        self.remove_epsilon()
        self.remove_unit()
        self.binarize()

    def print_rules(self):
        for lhs, rhs_list in self.rules.items():
            for rhs in rhs_list:
                print(f"{lhs} → {' '.join(rhs)}")


cfg = CFG()
cfg.add_rule("S", ["V", "T", "B", "Sg"])
cfg.add_rule("V", ["id", "VOTE"])
cfg.add_rule("VOTE", ["yes"])
cfg.add_rule("VOTE", ["no"])
cfg.add_rule("id", ["digit", "id"])
cfg.add_rule("id", ["digit"])
cfg.add_rule("digit", ["DIGIT"])
for d in "0123456789":
    cfg.add_rule("DIGIT", [d])

cfg.add_rule("T", ["ts"])
cfg.add_rule("T", ["T", "ts"])
cfg.add_rule("ts", ["digit", "digit", ":", "digit", "digit", ":", "digit", "digit"])

cfg.add_rule("B", ["bio"])
cfg.add_rule("bio", ["Bchar", "Bchars"])
cfg.add_rule("Bchars", ["Bchar", "Bchars"])
cfg.add_rule("Bchars", ["ε"])
for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
    cfg.add_rule("Bchar", [ch])

cfg.add_rule("Sg", ["sig"])
cfg.add_rule("sig", ["hex", "hex", "hex", "hex"])
for ch in "abcdef0123456789":
    cfg.add_rule("hex", [ch])


cfg.convert_to_cnf()
cfg.print_rules()
