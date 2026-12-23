import { IDepartment, IUser, ICourse } from "@/types";
import { create } from "zustand";

interface IAppStore {
  user: IUser | null;
  setUser: (data: IUser) => void;

  token: string | null;
  setToken: (token: string) => void;

  sidebar: boolean;
  setSidebar: (open: boolean) => void;

  departments: IDepartment[];
  setDepartments: (data: IDepartment[]) => void;

  courses: ICourse[];
  setCourses: (data: ICourse[]) => void;
}

export const useAppStore = create<IAppStore>((set) => ({
  user: null,
  setUser: (data: IUser) => set({ user: data }),

  token: null,
  setToken: (token: string) => set({ token }),

  sidebar: false,
  setSidebar: (state: boolean) => set({ sidebar: state }),

  departments: [],
  setDepartments: (data) => set({ departments: data }),

  courses: [],
  setCourses: (data) => set({ courses: data }),
}));
