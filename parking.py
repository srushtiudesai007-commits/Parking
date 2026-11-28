rates={
    "two-wheeler":20,
    "four-wheeler":50,
    "heavy-wheeler":100
}
v_type=input("vehicle type (two-wheeler / four-wheeler /heavy-wheeler): ")
hours=float (input("Hours parked :"))
fee=rates[v_type]*hours

print("Vehicle type:",v_type)
print("Hours:",hours)
print("total fee:",fee)
