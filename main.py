from task import Task
from orchestrator import Orchestrator
from tasks_impl import ExtractTask, PythonTask, SQLTask, NotifyTask

def process_data_logic():
    # Example logic for PythonTask
    return "Data processed by Python"

def main():
    # 1. Create Tasks
    extract_a = ExtractTask("Extract_Data_A")
    extract_b = ExtractTask("Extract_Data_B")
    
    transform = PythonTask("Transform_Data", process_data_logic)
    
    sql_query = SQLTask("Update_Database", "UPDATE logs SET status='PROCESSED'")
    
    notify = NotifyTask("Send_Final_Notification", "Pipeline execution finished successfully!")

    # 2. Define Dependencies
    # Extract A and B can run in parallel
    # Transform depends on both Extract A and B
    transform.add_dependency(extract_a)
    transform.add_dependency(extract_b)
    
    # SQL depends on Transform
    sql_query.add_dependency(transform)
    
    # Notify depends on SQL
    notify.add_dependency(sql_query)

    # 3. Initialize Orchestrator
    tasks = [extract_a, extract_b, transform, sql_query, notify]
    orchestrator = Orchestrator(tasks, max_workers=2)

    # 4. Run Pipeline
    orchestrator.run_pipeline()

if __name__ == "__main__":
    main()
