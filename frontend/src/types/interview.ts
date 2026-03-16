// 该文件负责声明前端使用的面试相关 TypeScript 类型。
export type InterviewType = "project" | "behavioral" | "mixed";

export interface InterviewSession {
  id: string;
  role: string;
  interviewType: InterviewType;
  status: "draft" | "in_progress" | "completed";
}


