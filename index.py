import random

# Inisialisasi jumlah worker dan daftar bebannya (semua mulai dari 0)
num_workers = 3
workers = [0] * num_workers

print("=" * 70)
print("DYNAMIC DISTRIBUTION 152024189 - Devarasya Rizky Amelia Putri")
print("=" * 70)
print(f"Jumlah Worker: {num_workers}\n")

# Agar hasil task duration-nya bisa diulang sama persis
random.seed(42)

# Membuat 20 task dengan durasi acak 2-15 detik, arrival tiap 3 detik
tasks = []
for i in range(1, 21):
    tasks.append({
        "id": i,
        "duration": random.randint(2, 15),
        "arrival": (i-1) * 3
    })

print("PROSES DISTRIBUSI TASK (20 TASK):")
print("-" * 70)
print(f"{'Task':<6} {'Arrival':<10} {'Durasi':<8} {'Worker':<8} {'Exp.Optimal':<14} {'Selesai':<10}")
print("-" * 70)

expected_times = []  # untuk menyimpan waktu ideal tiap task (arrival + durasi)

for task in tasks:
    # Memilih worker dengan beban paling kecil saat ini (load balancing sederhana)
    min_load = min(workers)
    chosen_worker = workers.index(min_load)
    
    # Task mulai paling cepat = max(beban worker sekarang, waktu arrival task)
    start_time = max(workers[chosen_worker], task["arrival"])
    
    # Waktu selesai = mulai + durasi
    completion_time = start_time + task["duration"]
    workers[chosen_worker] = completion_time  # update beban worker
    
    # Waktu optimal (tanpa antrian)
    expected_optimal = task["arrival"] + task["duration"]
    expected_times.append(expected_optimal)
    
    print(f"T-{task['id']:<3}  {task['arrival']:>3}s       {task['duration']:>3}s      "
          f"W-{chosen_worker + 1}      {expected_optimal:>3}s            {completion_time:>5.0f}s")

print("-" * 70)

print("\nHASIL AKHIR:")
print("=" * 40)
print("BEBAN AKHIR SETIAP WORKER:")
for i, load in enumerate(workers):
    print(f"Worker {i+1}: {load:.0f}s")

# Makespan = waktu paling lama di antara semua worker (yang selesai paling akhir)
print(f"\nMakespan (Total Waktu Selesai): {max(workers):.0f}s")

print("\nANALISIS EXPECTED OPTIMAL TIME:")
print("-" * 40)
avg_expected = sum(expected_times) / len(expected_times)
min_expected = min(expected_times)
max_expected = max(expected_times)

print(f"Rata-rata Expected Optimal: {avg_expected:.1f}s")
print(f"Minimum Expected Optimal  : {min_expected:.0f}s")
print(f"Maximum Expected Optimal  : {max_expected:.0f}s")

# Total waktu nganggur / antrian = beban real - beban ideal
total_waiting = sum(workers) - sum(expected_times)
print(f"\nTotal Waiting Time (antrian): {total_waiting:.0f}s")

# Selisih beban worker buat liat seberapa rata distribusinya
load_variance = max(workers) - min(workers)
print(f"Selisih Beban Worker (max-min): {load_variance:.0f}s")