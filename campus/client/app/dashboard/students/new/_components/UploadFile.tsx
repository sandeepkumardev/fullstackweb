import { Button } from "@/components/ui/button";
import { IAddNewStudent } from "@/schemas/student";
import { File, UploadCloud, X } from "lucide-react";
import Image from "next/image";
import { useEffect, useRef, useState } from "react";
import { FieldErrors, UseFormSetValue } from "react-hook-form";

function UploadFile({
  label,
  hint,
  value,
  setValue,
  name,
  errors,
}: {
  label: string;
  hint: string;
  value: File | undefined;
  setValue: UseFormSetValue<IAddNewStudent>;
  name: keyof IAddNewStudent;
  errors: FieldErrors<IAddNewStudent>;
}) {
  const inputRef = useRef<HTMLInputElement>(null);
  const [previewUrl, setPreviewUrl] = useState<string | undefined>();

  useEffect(() => {
    if (!value || !value.type.startsWith("image/")) {
      setPreviewUrl(undefined);
      return;
    }

    const url = URL.createObjectURL(value);
    setPreviewUrl(url);

    return () => URL.revokeObjectURL(url);
  }, [value]);

  const handleRemove = () => {
    setValue(name, undefined as never, {
      shouldValidate: true,
      shouldDirty: true,
      shouldTouch: true,
    });

    if (inputRef.current) {
      inputRef.current.value = "";
    }
  };

  return (
    <label
      className="h-56 relative flex cursor-pointer flex-col items-center justify-center gap-2 rounded-lg border border-dashed border-input bg-muted/40 px-4 py-8 text-center hover:bg-muted"
      onClick={() => inputRef.current?.click()}
    >
      {value ? (
        <div>
          {previewUrl ? (
            <Image src={previewUrl} alt={label} fill unoptimized className="rounded-lg object-contain" />
          ) : (
            <div className="flex h-40 w-full items-center justify-center rounded-lg bg-muted/40">
              <File className="size-14 text-muted-foreground" />
            </div>
          )}

          <Button
            type="button"
            variant="ghost"
            className="absolute right-1 top-1"
            onClick={(e) => {
              e.stopPropagation();
              handleRemove();
            }}
          >
            <X className="size-6 text-red-700" />
          </Button>
        </div>
      ) : (
        <>
          <UploadCloud className="size-5 text-muted-foreground" />
          <span className="text-body-sm font-medium">{label}</span>
          <span className="text-caption text-muted-foreground">{hint}</span>
        </>
      )}

      <input
        ref={inputRef}
        type="file"
        className="hidden"
        onClick={(e) => {
          e.stopPropagation();
        }}
        onChange={(e) => {
          const file = e.target.files?.[0];

          if (file) {
            setValue(name, file, {
              shouldValidate: true,
              shouldDirty: true,
              shouldTouch: true,
            });
          }
        }}
      />
      {errors[name] && <span className="text-destructive text-sm">{errors[name].message}</span>}
    </label>
  );
}

export default UploadFile;
