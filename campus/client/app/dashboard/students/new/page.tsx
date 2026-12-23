"use client";

import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { toast } from "@/components/ui/toast";
import { ArrowLeft, Loader } from "lucide-react";
import Link from "next/link";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { Label } from "@/components/ui/label";
import InputField from "./_components/InputField";
import { useRouter } from "next/navigation";
import { addNewStudent, IAddNewStudent } from "@/schemas/student";
import { useAppStore } from "@/stores/app.store";
import UploadFile from "./_components/UploadFile";

const Page = () => {
  const router = useRouter();
  const { token, courses } = useAppStore();

  const { register, handleSubmit, getValues, setValue, formState } = useForm<IAddNewStudent>({
    mode: "all",
    resolver: zodResolver(addNewStudent),
    defaultValues: {
      name: "MR. M",
      email: "abc@mit.edu",
      password: "Password1",
      confirmPassword: "Password1",
      roll_number: "MBDs",
      semester: "dfs",
      course_id: "",
      avatar: undefined,
    },
  });
  const errors = formState.errors;
  const isSubmitting = formState.isSubmitting;

  const onSubmit = async (data: IAddNewStudent) => {
    try {
      const formData = new FormData();

      formData.append("name", data.name);
      formData.append("email", data.email);
      formData.append("password", data.password);
      formData.append("confirm_password", data.confirmPassword);
      formData.append("roll_number", data.roll_number);
      formData.append("semester", data.semester);
      formData.append("course_id", data.course_id);
      if (data.avatar) {
        formData.append("avatar", data.avatar);
      }

      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/college/student`, {
        method: "POST",
        headers: {
          authorization: `Bearer ${token}`,
        },
        body: formData,
      });

      const json = await response.json();

      console.log(json);

      if (!json.success) {
        toast.add({
          type: "error",
          description: json.message || "Something went wrong!",
        });
        return;
      }

      toast.add({
        type: "success",
        description: json.message,
      });

      router.push("/dashboard/students");
    } catch (error) {
      console.log(error);
      toast.add({
        type: "error",
        description: "Something went wrong!",
      });
    }
  };

  return (
    <div className="space-y-6 p-4 md:p-6">
      <Link href="/dashboard/students" className="space-y-5 block">
        <Button variant={"ghost"}>
          <ArrowLeft />
          Back
        </Button>
      </Link>

      <Card className="border shadow max-w-7xl m-auto">
        <CardContent>
          {/* Header */}
          <div className="mb-5">
            <h2 className="text-lg font-semibold">Add New Student</h2>

            <p className="mt-1 text-sm text-muted-foreground">Fill all the required fields.</p>
          </div>

          <form onSubmit={handleSubmit(onSubmit)}>
            <div className="grid gap-4 sm:grid-cols-2">
              <div className="space-y-2">
                <label className="text-sm font-medium">Course</label>
                <select
                  {...register("course_id")}
                  defaultValue=""
                  className="w-full h-9 rounded-md border border-input px-3 py-2 text-sm outline-none focus:ring-1"
                >
                  <option value="" disabled>
                    Select Course
                  </option>

                  {courses.map((item) => (
                    <option key={item.id} value={item.id}>
                      {item.name}
                    </option>
                  ))}
                </select>
                {errors["course_id"] && <span className="text-destructive text-sm">{errors["course_id"].message}</span>}
              </div>
              <div className="space-y-1.5">
                <Label htmlFor="employee-id">Roll Number</Label>
                <InputField id="employee-id" placeholder="CS001" name="roll_number" register={register} errors={errors} />
              </div>
              <div className="space-y-1.5">
                <Label htmlFor="full-name">Full name</Label>
                <InputField id="full-name" placeholder="Dr. Elena Marsh" name="name" register={register} errors={errors} />
              </div>
              <div className="space-y-1.5">
                <Label htmlFor="owner-email">Email</Label>
                <InputField
                  id="owner-email"
                  type="email"
                  placeholder="elena.marsh@meridian.edu"
                  name="email"
                  register={register}
                  errors={errors}
                />
              </div>
              <div className="space-y-1.5">
                <Label htmlFor="password">Password</Label>
                <InputField
                  id="password"
                  type="password"
                  placeholder="**********"
                  name="password"
                  register={register}
                  errors={errors}
                />
              </div>
              <div className="space-y-1.5">
                <Label htmlFor="confirm-password">Confirm password</Label>
                <InputField
                  id="confirm-password"
                  type="password"
                  placeholder="**********"
                  name="confirmPassword"
                  register={register}
                  errors={errors}
                />
              </div>
              <div className="space-y-1.5">
                <UploadFile
                  label="Image"
                  hint="PNG or SVG, up to 5MB"
                  setValue={setValue}
                  name="avatar"
                  value={getValues("avatar")}
                  errors={errors}
                />
              </div>
            </div>
            <div className="mt-5">
              <Button type="submit" disabled={isSubmitting}>
                {isSubmitting && <Loader className="animate-spin" />} Add Student
              </Button>
            </div>
          </form>
        </CardContent>
      </Card>
    </div>
  );
};

export default Page;
