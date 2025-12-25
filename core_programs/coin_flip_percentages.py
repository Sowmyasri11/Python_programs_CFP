import random
def flip_coin_simulation(flip_count):
    if flip_count<=0:
        print("Flip count must be positive.")
        return
    heads_count=0
    for _ in range(flip_count):
        if random.random()<0.5:
            heads_count+=1
        tails_count=flip_count-heads_count
        print(f"Heads:{heads_count/flip_count*100:2f}%")
        print(f"Tails:{tails_count/flip_count*100:2f}%")

if __name__=="__main__":
    num_flips=int(input("Enter number of coin flips:"))
    flip_coin_simulation(num_flips)