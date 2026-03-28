import type { PageServerLoad } from "./$types";
import { API_URI } from "$env/static/private";
import type { LoadEvent } from "@sveltejs/kit";

interface ApiCall<PathParams, ReturnType> {
  call: (
    fetch: LoadEvent["fetch"],
    pathParams: PathParams,
  ) => Promise<ReturnType>;
}

const apiCallBase = <PathParams extends object, ReturnType extends object>(
  pathTemplate: string,
): ApiCall<PathParams, ReturnType> => ({
  call: async (fetch, pathParams) => {
    if (pathTemplate.length == 0 || pathTemplate[0] != "/")
      pathTemplate = "/".concat(pathTemplate);

    const path = Object.entries(pathParams).reduce<string>(
      (acc, [param, arg]) => acc.replace(`{${param}}`, arg),
      pathTemplate,
    );

    const url = new URL(`${API_URI}${path}`);
    const res = await fetch(url);
    return await res.json();
  },
});

type RoutinesPathParams = { id: string };
type WorkoutType = { name: string; type: string };
type RoutineType = { id: number; name: string; workouts: WorkoutType[] };

const routinesApi = apiCallBase<RoutinesPathParams, RoutineType>("/{id}");

export const load: PageServerLoad = async ({ fetch }) => {
  const routine = await routinesApi.call(fetch, { id: "1" });
  return { routine };
};
