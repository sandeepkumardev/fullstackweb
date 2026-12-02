import { create } from "zustand";

interface ICollege {
  id: string;
  name: string;
  logo_url: string;
}

interface IUser {
  id: string;
  name: string;
  email: string;
  avatar: string | null;
  is_active: boolean;
  college: ICollege;
}

interface IAppStore {
  user: IUser | null;
  setUser: (data: IUser) => void;

  sidebar: boolean;
  setSidebar: (open: boolean) => void;
}

export const useAppStore = create<IAppStore>((set) => ({
  user: null,
  setUser: (data: IUser) => set({ user: data }),

  sidebar: false,
  setSidebar: (state: boolean) => set({ sidebar: state }),
}));
