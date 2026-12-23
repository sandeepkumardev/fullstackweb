import { Input } from "@/components/ui/input";
import { IAddNewStudent } from "@/schemas/student";
import { Eye, EyeClosed } from "lucide-react";
import { useState } from "react";
import { FieldErrors, UseFormRegister } from "react-hook-form";

const InputField = ({
  id,
  placeholder,
  name,
  register,
  errors,
  type = "text",
}: {
  id: string;
  placeholder: string;
  name: keyof IAddNewStudent;
  register: UseFormRegister<IAddNewStudent>;
  errors: FieldErrors<IAddNewStudent>;
  type?: string;
}) => {
  const [showPassword, setShowPassword] = useState(false);

  return (
    <div>
      <div className="relative">
        <Input
          id={id}
          type={type === "password" && showPassword ? "text" : type}
          placeholder={placeholder}
          {...register(name)}
          className={errors[name] ? "border-destructive" : ""}
        />
        {type === "password" &&
          (showPassword ? (
            <Eye
              className="cursor-pointer absolute w-5 h-5 right-2 top-1/2 -translate-y-1/2 text-muted-foreground"
              onClick={() => setShowPassword(false)}
            />
          ) : (
            <EyeClosed
              className="cursor-pointer absolute w-5 h-5 right-2 top-1/2 -translate-y-1/2 text-muted-foreground"
              onClick={() => setShowPassword(true)}
            />
          ))}
      </div>
      {errors[name] && <span className="text-destructive text-sm">{errors[name].message}</span>}
    </div>
  );
};

export default InputField;
