import { z } from "zod";
import { fileSchema, imageSchema } from "./file";

export const registerCollegeSchema = z
  .object({
    collegeName: z
      .string()
      .trim()
      .min(1, { message: "College name is required" })
      .min(3, { message: "College name is too short" }),
    shortName: z
      .string()
      .trim()
      .min(1, { message: "College short name is required" })
      .min(3, { message: "College short name is too short" })
      .max(25, { message: "Short name is too large" }),
    collegeEmail: z.string().trim().email({ message: "Invalid email" }),
    website: z.string().trim().url({ message: "Website is invalid" }),
    phone: z.string().trim().min(1, { message: "Phone is required" }).min(10, { message: "Phone is too short" }),
    address: z.string().trim().min(1, { message: "Address is required" }).min(5, { message: "Address is too short" }),
    city: z.string().trim().min(1, { message: "City is required" }).min(2, { message: "City is too short" }),
    state: z.string().trim().min(1, { message: "State is required" }).min(2, { message: "State is too short" }),

    ownerName: z
      .string()
      .trim()
      .min(1, { message: "Owner name is required" })
      .min(3, { message: "Owner name is too short" }),
    ownerEmail: z.string().trim().email({ message: "Invalid email" }),
    password: z
      .string()
      .trim()
      .min(1, { message: "Password is required" })
      .min(8, { message: "Password is too short" })
      .regex(/[A-Z]/, "Password should contain a uppercase")
      .regex(/[0-9]/, "Password should contain a number"),
    confirmPassword: z.string().trim().min(1, { message: "Password is required" }),

    collegeLogo: imageSchema,
    collegeIDProof: fileSchema,
  })
  .refine((data) => data.password === data.confirmPassword, {
    message: "Passwords don't match",
    path: ["confirmPassword"],
  });

export type RegisterCollegeTypes = z.infer<typeof registerCollegeSchema>;
