import { z } from "zod";
import { imageSchema } from "./file";

export const addNewTeacher = z.object({
  name: z.string().trim().min(1, { message: "Teacher name is required" }).min(3, { message: "Teacher name is too short" }),
  email: z.string().trim().email({ message: "Invalid email" }),
  password: z
    .string()
    .trim()
    .min(1, { message: "Password is required" })
    .min(8, { message: "Password is too short" })
    .regex(/[A-Z]/, { message: "Password must contain at least one uppercase letter" })
    .regex(/[0-9]/, { message: "Password must contain at least one number" }),
  confirmPassword: z.string().trim().min(1, { message: "Password is required" }),

  employee_Id: z
    .string()
    .trim()
    .min(1, { message: "Employee ID is required" })
    .min(3, { message: "Employee ID is too short" }),
  designation: z
    .string()
    .trim()
    .min(1, { message: "Designation is required" })
    .min(3, { message: "Designation is too short" }),
  department_id: z.string().trim().min(1, { message: "Department is required" }),

  avatar: z.undefined().optional().or(imageSchema),
});

export type IAddNewTeacher = z.infer<typeof addNewTeacher>;
