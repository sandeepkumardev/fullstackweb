import { Button } from "@/components/ui/button";
import Link from "next/link";
import React from "react";

const Page = () => {
  return (
    <div>
      students page
      <Link href="/dashboard/students/new">
        <Button>Add new student</Button>
      </Link>
    </div>
  );
};

export default Page;
