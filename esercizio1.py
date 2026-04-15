B=[18,27,10,66,35,7]
incasso=0
for età in B:
    if età<12:
        costo=5
    elif età>65:
        costo=7
    else:
        costo=10
    incasso=incasso+costo
    print("l'incasso giornaliero è",incasso,"euro")
#%%
T=[9,16,10,5,54,23,22]
s=25
for temperatura in T:
    print("la temperatura attuale è",temperatura)
    if temperatura>s:
        print("richiesta assistenza")
        break
#%%
