import Link from "next/link";

export default function NotFound() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center bg-gray-50 px-6 text-center">
      <h1 className="text-8xl font-bold text-gray-900">404</h1>

      <h2 className="mt-4 text-2xl font-semibold text-gray-800">Page Not Found</h2>

      <p className="mt-2 max-w-md text-gray-500">
        Sorry, the page you are looking for doesn&apos;t exist or may have been moved.
      </p>

      <Link
        href="/"
        className="mt-6 rounded-lg bg-black px-6 py-3 text-sm font-medium text-white transition hover:bg-gray-800"
      >
        Back to Home
      </Link>
    </main>
  );
}
