#Given two sets of file hashes, find hashes that appear in either set but not both.
#A file hash is like a digital fingerprint of a file. they help us to check the integrity of a file and ensure that it has not been tampered with. By comparing file hashes, we can identify files that are unique to each set.
#Keep everything that is NOT shared.
hashes_a = {
    "hash001",
    "hash002",
    "hash003",
    "hash004"
}

hashes_b = {
    "hash003",
    "hash004",
    "hash005",
    "hash006"
}

different_hashes = hashes_a ^ hashes_b

print(different_hashes)  
#or we can use different_hashes=hash_a.symmetric_difference(hashes_b)