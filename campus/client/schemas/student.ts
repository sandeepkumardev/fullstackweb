import { z } from "zod";
import { imageSchema } from "./file";

export const addNewStudent = z.object({
  name: z.string().trim().min(1, { message: "Student name is required" }).min(3, { message: "Student name is too short" }),
  email: z.string().trim().email({ message: "Invalid email" }),
  password: z
    .string()
    .trim()
    .min(1, { message: "Password is required" })
    .min(8, { message: "Password is too short" })
    .regex(/[A-Z]/, { message: "Password must contain at least one uppercase letter" })
    .regex(/[0-9]/, { message: "Password must contain at least one number" }),
  confirmPassword: z.string().trim().min(1, { message: "Password is required" }),

  roll_number: z
    .string()
    .trim()
    .min(1, { message: "Roll Number is required" })
    .min(3, { message: "Roll Number is too short" }),
  semester: z.string().trim().min(1, { message: "Semester is required" }),
  course_id: z.string().trim().min(1, { message: "Course is required" }),

  avatar: z.undefined().optional().or(imageSchema),
});

export type IAddNewStudent = z.infer<typeof addNewStudent>;
