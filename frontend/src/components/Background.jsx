function Background() {
  return (
    <>
      <div className="fixed left-[-150px] top-[-150px] h-[350px] w-[350px] rounded-full bg-blue-600/20 blur-[120px]" />

      <div className="fixed right-[-150px] top-[150px] h-[350px] w-[350px] rounded-full bg-cyan-500/20 blur-[120px]" />

      <div className="fixed bottom-[-150px] left-1/2 h-[350px] w-[350px] -translate-x-1/2 rounded-full bg-purple-600/20 blur-[120px]" />
    </>
  );
}

export default Background;