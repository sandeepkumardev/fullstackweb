export type UserRole = "Owner" | "Teacher" | "Student";

export interface IFile {
  url: string;
  public_id: string;
  resource_type: string;
}

export interface ICollege {
  id: string;
  name: string;
  short_name: string;
  logo_url: string;
}

export interface IUser {
  id: string;
  name: string;
  email: string;
  role: UserRole;
  avatar_file: IFile | null;
  is_active: boolean;
  college: ICollege;
}

export interface ITeacher {
  id: string;
  designation: string;
  employee_id: string;
  joining_date: string;
  department: IDepartment;
  user: IUser;
}

export interface IDepartment {
  id: string;
  name: string;
  courses: ICourse[];
  total_courses: number;
}

export interface ICourse {
  id: string;
  name: string;
  duration: string;
  department: IDepartment;
  students: IStudent[];
  total_students: number;
}

export interface IStudent {
  id: string;
  user: IUser;
  semester: string;
  roll_number: string;
  enrollment_date: string;
  course: ICourse;
}
