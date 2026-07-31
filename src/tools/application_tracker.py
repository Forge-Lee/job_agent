import json
import os
from pathlib import Path
import datetime

class ApplicationTracker:
    def __init__(self, app_tracker_path: str = "data/applications.json"):
        self.record = None # list[dict], stores all the application records
        self.app_tracker_path = app_tracker_path

    def load_applications(self, path: str) -> list[dict]:
        if not os.path.isfile(path):
            return []

        content = Path(path).read_text(encoding="utf-8").strip()

        # Handle empty file
        if not content:
            return []

        try:
            data = json.loads(content)
        except json.JSONDecodeError:
            return []

        
        if isinstance(data, list):
            return data

        # If JSON is valid but not the expected shape
        return []

    def save_applications(self, applications: list[dict]) -> None:
        ''' format
        applications = [{
            "id" = 'not specified'
            "company" = 'not specified'
            "role" = 'not specified'
            "status" = 'not specified'
            "match_score" = 0.0
            "jd_path" = 'not specified'
            "match_report_path" = 'not specified'
            "cover_letter_path" = 'not specified'
            "linkedin_message_path" = 'not specified'
            "notes" = []
            "created_at" = 'not specified'
            "updated_at"  ='not specified'
        }]
        '''

        current_json_str = json.dumps(applications, indent=2)

        output_path = Path(self.app_tracker_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(current_json_str, encoding="utf-8")

    def add_application(self, record: dict) -> None:
        if self.record is None:
            self.record = self.load_applications(self.app_tracker_path)

        for index, rec in enumerate(self.record):
            if rec.get('id') == record.get('id'):
                self.record[index]['status'] = record['status']
                self.record[index]['match_score'] = record['match_score']
                self.record[index]['jd_path'] = record['jd_path']
                self.record[index]['match_report_path'] = record['match_report_path']
                self.record[index]['cover_letter_path'] = record['cover_letter_path']
                self.record[index]['linkedin_message_path'] = record['linkedin_message_path']
                self.record[index]['resume_bullets_path'] = record['resume_bullets_path']
                self.record[index]['notes'] = record['notes']
                self.record[index]['updated_at'] = record['updated_at']
                self.save_applications(self.record)
                return

        self.record.append(record)
        self.save_applications(self.record)


    def list_applications(self) -> list[dict]:
        if self.record is None:
            self.record = self.load_applications(self.app_tracker_path)
        return self.record
    
    def find_application(self, id: str):
        if self.record is None:
            self.record = self.load_applications(self.app_tracker_path)
        for rec in self.record:
            app_id = rec.get("id")
            if id == app_id:
                return rec
        return None
        
    def update_status(self, id: str, status: str):
        if self.record is None:
            self.record = self.load_applications(self.app_tracker_path)
        
        target = self.find_application(id)
        if target:
            self.record.remove(target)
            target['status'] = status
            target['updated_at'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.record.append(target)
            self.save_applications(self.record)
        else:
            raise ValueError("Application not found")
        