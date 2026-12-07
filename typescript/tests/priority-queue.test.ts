import { describe, expect, it } from "vitest";
import { MaxPriorityQueue, PriorityQueue } from "../src/helpers/PriorityQueue";

describe("PriorityQueue", () => {
    it("dequeues numbers in ascending order", () => {
        const pq = new PriorityQueue();
        for (const n of [1, 3, -1, 8, 4, -6, 0, 100]) {
            pq.enqueue(n);
        }

        const result: number[] = [];
        while (pq.size() > 0) {
            result.push(pq.dequeue());
        }

        expect(result).toEqual([-6, -1, 0, 1, 3, 4, 8, 100]);
    });

    it("dequeues numbers in descending order for MaxPriorityQueue", () => {
        const maxPq = new MaxPriorityQueue();
        for (const n of [1, 3, -1, 8, 4]) {
            maxPq.enqueue(n);
        }

        const result: number[] = [];
        while (maxPq.size() > 0) {
            result.push(maxPq.dequeue());
        }

        expect(result).toEqual([8, 4, 3, 1, -1]);
    });
});
