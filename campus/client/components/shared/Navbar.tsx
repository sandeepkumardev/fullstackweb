import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar";
import { useAppStore } from "@/stores/app.store";
import { Menu, Sidebar } from "lucide-react";

const Navbar = () => {
  const { user, setSidebar } = useAppStore();
  return (
    <div className="h-15 border-b-[0.5px] shadow flex items-center justify-between px-5 py-2">
      <div className="flex items-center gap-2">
        <Menu
          className="cursor-pointer h-5 mr-2 ml-0 sm:-ml-12 transition-all duration-300"
          onClick={() => setSidebar(true)}
        />
        <Avatar>
          <AvatarImage src={user?.college.logo_url} />
          <AvatarFallback>{user?.college.name[0].toUpperCase()}</AvatarFallback>
        </Avatar>
        <h2>{user?.college.name}</h2>
      </div>
      <div>
        <Avatar>
          <AvatarImage src={user?.avatar || ""} />
          <AvatarFallback>{user?.name[0].toUpperCase()}</AvatarFallback>
        </Avatar>
      </div>
    </div>
  );
};

export default Navbar;

// sticky top-0 h-15 bg-white
