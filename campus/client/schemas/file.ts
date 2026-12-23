import { z } from "zod";

const MAX_FILE_SIZE = 5 * 1024 * 1024;

export const imageSchema = z
  .instanceof(File, { message: "File is required" })
  .refine((file) => file.size <= MAX_FILE_SIZE, {
    message: "Max file size is 5MB",
  })
  .refine((file) => ["image/png", "image/svg+xml", "image/jpeg"].includes(file.type), {
    message: "File type must be PNG, SVG, or JPEG",
  });

export const fileSchema = z
  .instanceof(File, { message: "File is required" })
  .refine((file) => file.size <= MAX_FILE_SIZE, {
    message: "Max file size is 5MB",
  })
  .refine((file) => ["application/pdf", "application/msword", "image/png", "image/jpeg"].includes(file.type), {
    message: "File type must be PDF, Word, PNG, or JPEG",
  });
