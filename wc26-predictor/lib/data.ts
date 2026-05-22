export type Direction = "up" | "down" | "flat";

export interface Player {
  n: string;
  p: number;
  t: string;
  d: Direction;
}

export const PLAYERS: Player[] = [
  { n: "Priya R",  p: 142, t: "+5", d: "up" },
  { n: "Marco D",  p: 139, t: "+3", d: "up" },
  { n: "Aiko T",   p: 131, t: "+1", d: "down" },
  { n: "Jamie K",  p: 128, t: "+3", d: "up" },
  { n: "Sven O",   p: 124, t: "0",  d: "flat" },
  { n: "Lena F",   p: 121, t: "-2", d: "down" },
  { n: "Omar B",   p: 117, t: "+4", d: "up" },
  { n: "Kai H",    p: 113, t: "-1", d: "down" },
  { n: "Rosa V",   p: 110, t: "0",  d: "flat" },
  { n: "Theo P",   p: 107, t: "+1", d: "up" },
  { n: "Hina M",   p: 103, t: "+2", d: "up" },
  { n: "Diego A",  p: 99,  t: "-3", d: "down" },
];

export interface Team {
  c: string;
  f: string;
  full: string;
}

export const TEAMS: Record<string, Team> = {
  ESP: { c: "ESP", f: "ES", full: "Spain" },
  BRA: { c: "BRA", f: "BR", full: "Brazil" },
  FRA: { c: "FRA", f: "FR", full: "France" },
  CRC: { c: "CRC", f: "CR", full: "Costa Rica" },
  ARG: { c: "ARG", f: "AR", full: "Argentina" },
  KOR: { c: "KOR", f: "KR", full: "South Korea" },
  GER: { c: "GER", f: "DE", full: "Germany" },
  MAR: { c: "MAR", f: "MA", full: "Morocco" },
  NED: { c: "NED", f: "NL", full: "Netherlands" },
  SEN: { c: "SEN", f: "SN", full: "Senegal" },
  MEX: { c: "MEX", f: "MX", full: "Mexico" },
  CAN: { c: "CAN", f: "CA", full: "Canada" },
  POR: { c: "POR", f: "PT", full: "Portugal" },
  AUS: { c: "AUS", f: "AU", full: "Australia" },
  USA: { c: "USA", f: "US", full: "United States" },
  JAM: { c: "JAM", f: "JM", full: "Jamaica" },
  ENG: { c: "ENG", f: "GB", full: "England" },
  JPN: { c: "JPN", f: "JP", full: "Japan" },
};

export type MatchState = "open" | "final" | "live";

export interface Score { a: number; b: number; }

export interface Match {
  id: string;
  d: string;
  date: string;
  time: string;
  a: Team;
  b: Team;
  grp: string;
  state: MatchState;
  my: Score | null;
  res: Score | null;
  pts?: number;
  ko?: string;
  venue?: string;
}

export const MATCHES: Match[] = [
  { id: "1", d: "Today",     date: "Thu · Jun 12", time: "15:00", a: TEAMS.ESP, b: TEAMS.BRA, grp: "C", state: "open",  my: null,          res: null,         ko: "2d 14h", venue: "Estadio Azteca, Mexico City" },
  { id: "2", d: "Today",     date: "Thu · Jun 12", time: "18:00", a: TEAMS.FRA, b: TEAMS.CRC, grp: "D", state: "open",  my: { a: 3, b: 0 }, res: null,         ko: "2d 17h", venue: "SoFi Stadium, Los Angeles" },
  { id: "3", d: "Today",     date: "Thu · Jun 12", time: "21:00", a: TEAMS.ARG, b: TEAMS.KOR, grp: "E", state: "open",  my: { a: 2, b: 0 }, res: null,         ko: "2d 20h", venue: "MetLife Stadium, New York" },
  { id: "4", d: "Tomorrow",  date: "Fri · Jun 13", time: "15:00", a: TEAMS.GER, b: TEAMS.MAR, grp: "F", state: "open",  my: null,          res: null,         ko: "3d 14h", venue: "AT&T Stadium, Dallas" },
  { id: "5", d: "Tomorrow",  date: "Fri · Jun 13", time: "18:00", a: TEAMS.NED, b: TEAMS.SEN, grp: "G", state: "open",  my: null,          res: null,         ko: "3d 17h", venue: "Levi's Stadium, San Francisco" },
  { id: "6", d: "Tomorrow",  date: "Fri · Jun 13", time: "21:00", a: TEAMS.POR, b: TEAMS.AUS, grp: "H", state: "open",  my: { a: 2, b: 0 }, res: null,         ko: "3d 20h", venue: "Mercedes-Benz Stadium, Atlanta" },
  { id: "7", d: "Yesterday", date: "Wed · Jun 11", time: "18:00", a: TEAMS.MEX, b: TEAMS.CAN, grp: "A", state: "final", my: { a: 2, b: 1 }, res: { a: 2, b: 1 }, pts: 5 },
  { id: "8", d: "Yesterday", date: "Wed · Jun 11", time: "21:00", a: TEAMS.USA, b: TEAMS.JAM, grp: "B", state: "final", my: { a: 2, b: 0 }, res: { a: 1, b: 1 }, pts: 0 },
];

export const ME_NAME = "Jamie K";
