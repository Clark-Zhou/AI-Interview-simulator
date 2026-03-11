export type InterviewType = "project" | "behavioral" | "mixed";

export interface InterviewSession {
  id: string;
  role: string;
  interviewType: InterviewType;
  status: "draft" | "in_progress" | "completed";
}

