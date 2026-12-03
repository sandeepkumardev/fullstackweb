export type IRole = "Owner" | "Teacher" | "Student";

export interface ICollege {
  id: string;
  name: string;
  logo_url: string;
}

export interface IUser {
  id: string;
  name: string;
  email: string;
  role: IRole;
  avatar: string | null;
  is_active: boolean;
  college: ICollege;
}
