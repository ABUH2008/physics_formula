# Physics Formula Calculator
# This program allows the user to calculate different physics quantities.


def calculate_workdone(force, distance):
    return force * distance


def calculate_acceleration_from_force(force, mass):
    return force / mass


def calculate_acceleration_from_velocity(u, v, t):
    return (v - u) / t


def calculate_velocity_distance_time(distance, time):
    return distance / time


def calculate_velocity_uat(u, a, t):
    return u + a * t


def calculate_impulse_force_time(force, time):
    return force * time


def calculate_impulse_momentum(mass, u, v):
    return mass * (v - u)


while True:
    print("\nPHYSICS FORMULA CALCULATOR")
    print("1. Work Done (W = F × d)")
    print("2. Acceleration (a = F / m)")
    print("3. Acceleration (a = (v - u) / t)")
    print("4. Velocity (v = d / t)")
    print("5. Velocity (v = u + at)")
    print("6. Impulse (J = F × t)")
    print("7. Impulse (J = m(v - u))")
    print("8. Exit")

    choice = input("\nEnter your choice (1-8): ")

    if choice == "1":
        F = float(input("Enter force (N): "))
        d = float(input("Enter distance (m): "))
        print("Work Done =", calculate_workdone(F, d), "Joules")

    elif choice == "2":
        F = float(input("Enter force (N): "))
        m = float(input("Enter mass (kg): "))
        print("Acceleration =", calculate_acceleration_from_force(F, m), "m/s²")

    elif choice == "3":
        u = float(input("Enter initial velocity (m/s): "))
        v = float(input("Enter final velocity (m/s): "))
        t = float(input("Enter time (s): "))
        print("Acceleration =", calculate_acceleration_from_velocity(u, v, t), "m/s²")

    elif choice == "4":
        d = float(input("Enter distance (m): "))
        t = float(input("Enter time (s): "))
        print("Velocity =", calculate_velocity_distance_time(d, t), "m/s")

    elif choice == "5":
        u = float(input("Enter initial velocity (m/s): "))
        a = float(input("Enter acceleration (m/s²): "))
        t = float(input("Enter time (s): "))
        print("Final Velocity =", calculate_velocity_uat(u, a, t), "m/s")

    elif choice == "6":
        F = float(input("Enter force (N): "))
        t = float(input("Enter time (s): "))
        print("Impulse =", calculate_impulse_force_time(F, t), "Ns")

    elif choice == "7":
        m = float(input("Enter mass (kg): "))
        u = float(input("Enter initial velocity (m/s): "))
        v = float(input("Enter final velocity (m/s): "))
        print("Impulse =", calculate_impulse_momentum(m, u, v), "Ns")

    elif choice == "8":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Try again.")
