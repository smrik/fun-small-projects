export default function Flag({ code, big }: { code: string; big?: boolean }) {
  return (
    <span className={`flag${big ? " big" : ""}`}>{code}</span>
  );
}
