function Navbar() {
  return (
    <header className="sticky top-0 z-50 border-b border-slate-200 bg-white/90 backdrop-blur">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">Finance AI</h1>
          <p className="text-sm text-slate-500">
            Personal finance dashboard with AI insights
          </p>
        </div>

        <div className="rounded-full bg-slate-900 px-4 py-2 text-sm font-medium text-white">
          FastAPI + React
        </div>
      </div>
    </header>
  );
}

export default Navbar;