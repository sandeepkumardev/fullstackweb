import { useAppStore } from "@/stores/app.store";
import { SidebarClose } from "lucide-react";

const Sidebar = () => {
  const { sidebar, setSidebar } = useAppStore();

  return (
    <>
      <div className="hidden sm:block p-2 py-4 border-r-[0.5px] h-[calc(100vh-60px)] bg-white w-50">
        <SidebarContent />
      </div>

      <div
        className={`${sidebar ? "block" : "hidden"} sm:hidden bg-black/80 fixed left-0 top-0 h-screen w-screen`}
        onClick={() => setSidebar(false)}
      >
        <div className="w-50 h-screen border-r-[0.5px] bg-white" onClick={(e) => e.stopPropagation()}>
          <div className="border-b-[0.5px] h-15 p-2 flex justify-end items-center">
            <SidebarClose onClick={() => setSidebar(false)} className="" />
          </div>
          <div className="p-2 py-2">
            <SidebarContent />
          </div>
        </div>
      </div>
    </>
  );
};

const SidebarContent = () => {
  return <div>sidebar</div>;
};

export default Sidebar;

// sticky left-0 top-15 bg-white
