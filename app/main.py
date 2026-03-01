import argparse
import sys
from storage import load_tasks, save_tasks, load_devices, save_devices
import network_logic as net_logic
import task_logic as t_logic
import ai_logic

def main():
    parser = argparse.ArgumentParser(description="Sentinel Monitor Mega Project CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Tasks Subparser
    task_parser = subparsers.add_parser("tasks", help="Manage productivity tasks")
    task_sub = task_parser.add_subparsers(dest="action", help="Task actions")
    
    task_sub.add_parser("list", help="List all tasks")
    
    add_task_p = task_sub.add_parser("add", help="Add a new task")
    add_task_p.add_argument("title", help="Task title")
    add_task_p.add_argument("--priority", default="MEDIUM", choices=["HIGH", "MEDIUM", "LOW"], help="Task priority")
    
    done_task_p = task_sub.add_parser("done", help="Mark task as completed")
    done_task_p.add_argument("id", type=int, help="Task ID")
    
    del_task_p = task_sub.add_parser("delete", help="Delete a task")
    del_task_p.add_argument("id", type=int, help="Task ID")

    edit_task_p = task_sub.add_parser("edit", help="Edit a task")
    edit_task_p.add_argument("id", type=int, help="Task ID")
    edit_task_p.add_argument("--title", help="New task title")
    edit_task_p.add_argument("--priority", choices=["HIGH", "MEDIUM", "LOW"], help="New priority")

    # Network Subparser
    net_parser = subparsers.add_parser("network", help="Manage network monitoring")
    net_sub = net_parser.add_subparsers(dest="action", help="Network actions")
    
    net_sub.add_parser("scan", help="Scan all devices")
    net_sub.add_parser("list", help="List monitored devices")
    net_sub.add_parser("analyze", help="Run AI health analysis")
    
    add_dev_p = net_sub.add_parser("add", help="Add a device to monitor")
    add_dev_p.add_argument("label", help="Device label")
    add_dev_p.add_argument("ip", help="Device IP address")

    del_dev_p = net_sub.add_parser("delete", help="Remove a device")
    del_dev_p.add_argument("id", type=int, help="Device ID")

    edit_dev_p = net_sub.add_parser("edit", help="Edit a device")
    edit_dev_p.add_argument("id", type=int, help="Device ID")
    edit_dev_p.add_argument("--label", help="New device label")
    edit_dev_p.add_argument("--ip", help="New IP address")

    args = parser.parse_args()

    if args.command == "tasks":
        tasks = load_tasks()
        if args.action == "list":
            print(t_logic.list_tasks(tasks))
        elif args.action == "add":
            print(t_logic.add_task(tasks, args.title, args.priority))
            save_tasks(tasks)
        elif args.action == "done":
            print(t_logic.update_status(tasks, args.id))
            save_tasks(tasks)
        elif args.action == "delete":
            print(t_logic.delete_task(tasks, args.id))
            save_tasks(tasks)
        elif args.action == "edit":
            print(t_logic.edit_task(tasks, args.id, args.title, args.priority))
            save_tasks(tasks)
        else:
            task_parser.print_help()

    elif args.command == "network":
        devices = load_devices()
        if args.action == "scan":
            print("Scanning devices...")
            print(net_logic.scan_all_devices(devices))
            save_devices(devices)
        elif args.action == "list":
            print(net_logic.list_devices(devices))
        elif args.action == "add":
            print(net_logic.add_device(devices, args.label, args.ip))
            save_devices(devices)
        elif args.action == "delete":
            print(net_logic.delete_device(devices, args.id))
            save_devices(devices)
        elif args.action == "edit":
            print(net_logic.edit_device(devices, args.id, args.label, args.ip))
            save_devices(devices)
        elif args.action == "analyze":
            print("Analyzing network health...")
            ai_logic.analyze_devices(devices)
            save_devices(devices)
            print("Analysis complete. Use 'network list' to see results.")
        else:
            net_parser.print_help()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()