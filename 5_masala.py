kitob={
    "Ali": "+998901112233",
    "Muhammad": "+998904445566",
    "Vali": "+998907778899",
    "Nozima": "+998902223344",
}

saralangan=dict(sorted(kitob.items(), key=lambda p: len(p[0])))

print(saralangan)
