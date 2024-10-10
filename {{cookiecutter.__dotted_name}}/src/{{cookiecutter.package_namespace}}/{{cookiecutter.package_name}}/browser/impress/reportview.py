# -*- coding: utf-8 -*-

from senaite.impress.analysisrequest.reportview import \
    MultiReportView as BaseMultiReportView


class MultiReportView(BaseMultiReportView):
    """Controller view for multi-reports
    """
    def __init__(self, context, collection, request):
        super(MultiReportView, self).__init__(collection, request)

    @property
    def primary_sample(self):
        """Primary sample of the collection
        """
        if len(self.collection) == 0:
            raise ValueError("No reports in collection!")
        return self.collection[0]


class SingleReportView(MultiReportView):
    """Controller view for single-reports
    """
    def __init__(self, context, model, request):
        super(SingleReportView, self).__init__(context, [model], request)
