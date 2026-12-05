export type UserRole = "Owner" | "Teacher" | "Student";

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
  avatar: string | null;
  is_active: boolean;
  college: ICollege;
}
