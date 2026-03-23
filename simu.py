from tkinter import *
import random

class Process:
    def __init__(self, pid, arrival_time, burst_time, priority=0):
        self.pid = pid
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.remaining_time = burst_time
        self.priority = priority
        self.start_time = -1
        self.end_time = -1
        self.waiting_time = 0
        self.turnaround_time = 0

class SchedulerSimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("The Scheduling Simulator (Non-Preemptive)")
        self.root.geometry("1000x900")
        self.root.configure(bg="light blue")


        self.num_processes = 0
        self.process_entries = []
        self.processes = []
        self.time_unit_width = 30
        self.bar_height = 50
        self.colors = {}


        self.create_main_ui()

    def create_main_ui(self):

        title_label = Label(
            self.root, text="The Scheduling Simulator (Non-Preemptive)", bg="blue", fg="white", font=("Helvetica", 16, "bold")
        )
        title_label.pack(pady=10)


        frame = Frame(self.root, bg="yellow", relief=RIDGE, borderwidth=10)
        frame.pack(pady=10)

        Label(frame, text="Enter Number of Processes:", bg="yellow", fg="red", font="bold").grid(row=0, column=0)
        self.num_processes_entry = Entry(frame, width=5)
        self.num_processes_entry.grid(row=0, column=1)
        Button(frame, text="Generate Table", bg="green", fg="white", command=self.generate_process_table).grid(row=0, column=2)




        self.process_input_frame = Frame(self.root, bg="yellow", relief=RIDGE, borderwidth=10)
        self.process_input_frame.pack(pady=10)


        self.canvas = Canvas(self.root, height=100, width=1000, bg="light blue")
        self.canvas.pack(pady=10)


        button_frame = Frame(self.root)
        button_frame.pack(pady=10)

        Button(button_frame, text="Run FCFS", bg="orange", fg="white", relief=RIDGE, command=self.run_fcfs).grid(row=0, column=0, padx=10)
        Button(button_frame, text="Run SJF", bg="orange", fg="white", relief=RIDGE, command=self.run_sjf).grid(row=0, column=1, padx=10)
        Button(button_frame, text="Run Priority", bg="orange", fg="white", relief=RIDGE, command=self.run_priority).grid(row=0, column=2, padx=10)
        Button(button_frame, text="Clear", bg="red", fg="white", relief=RIDGE, command=self.clear_all).grid(row=0, column=3, padx=10)


        self.result_frame = Frame(self.root, bg="yellow", relief=RIDGE, borderwidth=10)
        self.result_frame.pack(pady=10)


        average_frame = Frame(self.root, bg="yellow", relief=RIDGE, borderwidth=10)
        average_frame.pack(pady=10)

        Label(average_frame, text="Average Waiting Time:", bg="yellow", fg="red", font="bold").grid(row=0, column=0)
        self.avg_waiting_time_label = Label(average_frame, text="0.00", bg="white", width=10)
        self.avg_waiting_time_label.grid(row=0, column=1)

        Label(average_frame, text="Average Turnaround Time:", bg="yellow", fg="red", font="bold").grid(row=1, column=0)
        self.avg_turnaround_time_label = Label(average_frame, text="0.00", bg="white", width=10)
        self.avg_turnaround_time_label.grid(row=1, column=1)

    def generate_process_table(self):
        for widget in self.process_input_frame.winfo_children():
            widget.destroy()

        try:
            self.num_processes = int(self.num_processes_entry.get())
        except ValueError:
            self.num_processes = 0

        if self.num_processes <= 0:
            return

        Label(self.process_input_frame, text="PID", bg="green", fg="white", width=10).grid(row=0, column=0)
        Label(self.process_input_frame, text="Arrival Time", bg="green", fg="white", width=15).grid(row=0, column=1)
        Label(self.process_input_frame, text="Burst Time", bg="green", fg="white", width=15).grid(row=0, column=2)
        Label(self.process_input_frame, text="Priority", bg="green", fg="white", width=10).grid(row=0, column=3)

        self.process_entries = []
        for i in range(self.num_processes):
            pid_entry = Entry(self.process_input_frame, width=10)
            pid_entry.insert(0, f"P{i + 1}")
            pid_entry.grid(row=i + 1, column=0)

            arrival_entry = Entry(self.process_input_frame, width=15)
            arrival_entry.grid(row=i + 1, column=1)

            burst_entry = Entry(self.process_input_frame, width=15)
            burst_entry.grid(row=i + 1, column=2)

            priority_entry = Entry(self.process_input_frame, width=10)
            priority_entry.grid(row=i + 1, column=3)

            self.process_entries.append((pid_entry, arrival_entry, burst_entry, priority_entry))

    def collect_process_data(self):
        self.processes.clear()
        for pid_entry, arrival_entry, burst_entry, priority_entry in self.process_entries:
            pid = pid_entry.get()
            arrival_time = int(arrival_entry.get())
            burst_time = int(burst_entry.get())
            priority = int(priority_entry.get()) if priority_entry.get() else 0
            self.processes.append(Process(pid, arrival_time, burst_time, priority))

    def assign_colors(self):
        self.colors = {}
        for process in self.processes:
            self.colors[process.pid] = f"#{random.randint(0, 255):02x}{random.randint(0, 255):02x}{random.randint(0, 255):02x}"

    def draw_gantt_chart(self, schedule):
        self.canvas.delete("all")
        start_x = 10
        for pid, start_time, end_time in schedule:
            bar_width = (end_time - start_time) * self.time_unit_width
            self.canvas.create_rectangle(start_x, 20, start_x + bar_width, 20 + self.bar_height,
                                         fill=self.colors[pid], outline="black")
            self.canvas.create_text(start_x + bar_width / 2, 45, text=pid, fill="black")
            self.canvas.create_text(start_x, 75, text=str(start_time), fill="black")
            self.canvas.create_text(start_x + bar_width, 75, text=str(end_time), fill="black")
            start_x += bar_width

    def calculate_averages(self):
        total_waiting_time = sum(process.waiting_time for process in self.processes)
        total_turnaround_time = sum(process.turnaround_time for process in self.processes)
        avg_waiting_time = total_waiting_time / len(self.processes)
        avg_turnaround_time = total_turnaround_time / len(self.processes)

        self.avg_waiting_time_label.config(text=f"{avg_waiting_time:.2f}")
        self.avg_turnaround_time_label.config(text=f"{avg_turnaround_time:.2f}")

    def display_results(self):
        for widget in self.result_frame.winfo_children():
            widget.destroy()

        Label(self.result_frame, text="PID", bg="green", fg="white", width=10).grid(row=0, column=0)
        Label(self.result_frame, text="Waiting Time", bg="green", fg="white", width=15).grid(row=0, column=1)
        Label(self.result_frame, text="Turnaround Time", bg="green", fg="white", width=15).grid(row=0, column=2)
        Label(self.result_frame, text="Completion Time", bg="green", fg="white", width=15).grid(row=0, column=3)

        for i, process in enumerate(self.processes):
            Label(self.result_frame, text=process.pid, bg="yellow", width=10).grid(row=i + 1, column=0)
            Label(self.result_frame, text=str(process.waiting_time), bg="yellow", width=15).grid(row=i + 1, column=1)
            Label(self.result_frame, text=str(process.turnaround_time), bg="yellow", width=15).grid(row=i + 1, column=2)
            Label(self.result_frame, text=str(process.end_time), bg="yellow", width=15).grid(row=i + 1, column=3)

        self.calculate_averages()

    def clear_all(self):
        self.num_processes_entry.delete(0, END)
        
        for widget in self.process_input_frame.winfo_children():
            widget.destroy()
        self.canvas.delete("all")
        for widget in self.result_frame.winfo_children():
            widget.destroy()
        self.avg_waiting_time_label.config(text="0.00")
        self.avg_turnaround_time_label.config(text="0.00")

    def run_fcfs(self):
        self.collect_process_data()
        self.assign_colors()
        self.processes.sort(key=lambda p: p.arrival_time)
        current_time = 0
        schedule = []
        for process in self.processes:
            process.start_time = max(current_time, process.arrival_time)
            process.end_time = process.start_time + process.burst_time
            process.waiting_time = process.start_time - process.arrival_time
            process.turnaround_time = process.end_time - process.arrival_time
            schedule.append((process.pid, process.start_time, process.end_time))
            current_time = process.end_time
        self.draw_gantt_chart(schedule)
        self.display_results()

    def run_sjf(self):
        self.collect_process_data()
        self.assign_colors()
        self.processes.sort(key=lambda p: (p.arrival_time, p.burst_time))
        current_time = 0
        completed_processes = []
        schedule = []
        while len(completed_processes) < len(self.processes):
            ready_queue = [p for p in self.processes if p not in completed_processes and p.arrival_time <= current_time]
            if ready_queue:
                ready_queue.sort(key=lambda p: p.burst_time)
                process = ready_queue[0]
                process.start_time = max(current_time, process.arrival_time)
                process.end_time = process.start_time + process.burst_time
                process.waiting_time = process.start_time - process.arrival_time
                process.turnaround_time = process.end_time - process.arrival_time
                schedule.append((process.pid, process.start_time, process.end_time))
                current_time = process.end_time
                completed_processes.append(process)
            else:
                current_time += 1
        self.draw_gantt_chart(schedule)
        self.display_results()

    def run_priority(self):
        self.collect_process_data()
        self.assign_colors()
        self.processes.sort(key=lambda p: (p.arrival_time, p.priority))
        current_time = 0
        completed_processes = []
        schedule = []
        while len(completed_processes) < len(self.processes):
            ready_queue = [p for p in self.processes if p not in completed_processes and p.arrival_time <= current_time]
            if ready_queue:
                ready_queue.sort(key=lambda p: p.priority)
                process = ready_queue[0]
                process.start_time = max(current_time, process.arrival_time)
                process.end_time = process.start_time + process.burst_time
                process.waiting_time = process.start_time - process.arrival_time
                process.turnaround_time = process.end_time - process.arrival_time
                schedule.append((process.pid, process.start_time, process.end_time))
                current_time = process.end_time
                completed_processes.append(process)
            else:
                current_time += 1
        self.draw_gantt_chart(schedule)
        self.display_results()




root = Tk()
simulator = SchedulerSimulator(root)
root.mainloop()
