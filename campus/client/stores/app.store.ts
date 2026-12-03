import { IUser } from "@/types";
import { create } from "zustand";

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
