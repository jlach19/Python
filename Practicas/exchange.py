def exchangeable_value(budget, exchange_rate, spread, denomination):
    exchange_rate += exchange_rate * spread/100 
    cambio  = int(budget / exchange_rate)
    result = int(cambio / denomination) * denomination
    return result
    
print(exchangeable_value(127.25, 1.20, 10, 20))