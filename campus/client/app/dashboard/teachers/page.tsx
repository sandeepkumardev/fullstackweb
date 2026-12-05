import { Button } from "@/components/ui/button";
import Link from "next/link";
import React from "react";

const Page = () => {
  return (
    <div>
      taechers page
      <Link href="/dashboard/teachers/new">
        <Button>Add new teacher</Button>
      </Link>
    </div>
  );
};

export default Page;
