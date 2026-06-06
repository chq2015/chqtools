import random
blessing=["a","b","c","d"]
i=""
def random_blessing():
    global i
    i=random.choice(blessing)
    if i=="a":
        print(" ╠══════════════════════════════╣")
        print(" ║   _____ _     _              ║")
        print(" ║  |  ___(_)___| |_ ___ _ __   ║")
        print(" ║  | |_  | / __| __/ _ \ '__|  ║")
        print(" ║  |  _| | \__ \ ||  __/ |     ║")
        print(" ║  |  _| | \__ \ ||  __/ |     ║")
        print(" ║  |_|   |_|___/\__\___|_|     ║")
        print(" ║                              ║")
        print(" ║   __  __          ____       ║")
        print(" ║  |  \/  | ___  __/ ___|      ║")
        print(" ║  | |\/| |/ _ \/_ \___ \      ║")
        print(" ║  | |  | | (_) |__| |__) |    ║")
        print(" ║  |_|  |_|\___/    |____/     ║")
        print(" ╚══════════════════════════════╝")
        print("")
